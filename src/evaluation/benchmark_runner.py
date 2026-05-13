"""
Benchmark runner for TeleQnA evaluation.
Runs the RAG pipeline against TeleQnA MCQ questions and reports metrics.
"""
import sys
import json
import asyncio
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent
sys.path.insert(0, str(ROOT))


async def run_benchmark(max_questions=20):
    """Run evaluation benchmark on TeleQnA samples."""
    from data.teleqna_samples import get_teleqna_samples
    from src.evaluation.evaluator import TelecomRAGEvaluator

    samples = get_teleqna_samples()[:max_questions]
    evaluator = TelecomRAGEvaluator()

    print(f"Running benchmark on {len(samples)} TeleQnA questions...")
    print("=" * 50)

    # Try to use the full RAG pipeline
    try:
        from src.ingestion.embedder import EmbeddingPipeline
        from src.retrieval.vector_store import TelecomVectorStore
        from src.retrieval.bm25_retriever import BM25Retriever
        from src.retrieval.hybrid_retriever import HybridRetriever
        from src.generation.faithfulness import FaithfulnessChecker

        embedder = EmbeddingPipeline(index_dir=str(ROOT / "indices"))
        index = embedder.load_index()
        if index is None:
            print("No index found. Run the API server first to build the index.")
            print("  python -m uvicorn api.main:app --port 8000")
            return

        vs = TelecomVectorStore(index=index, chunks=embedder.chunks, metadata=embedder.metadata)
        bm25 = BM25Retriever(embedder.chunks, embedder.metadata)
        retriever = HybridRetriever(vs, bm25)
        faith_checker = FaithfulnessChecker()

        ranked_lists = []
        ground_truths = []
        predictions = []
        faith_scores = []

        for i, q in enumerate(samples):
            question = q["question"]
            options = q["options"]
            correct = q["answer"]

            # Retrieve
            results = retriever.retrieve(question, k=5)

            # Build context
            context = " ".join([r["text"] for r in results[:3]])

            # Score each option by overlap with retrieved context
            option_scores = {}
            ctx_lower = context.lower()
            for key, val in options.items():
                score = 0
                for word in val.lower().split():
                    if len(word) > 3 and word in ctx_lower:
                        score += 1
                option_scores[key] = score

            ranked = sorted(option_scores, key=option_scores.get, reverse=True)
            predicted = ranked[0]

            ranked_lists.append(ranked)
            ground_truths.append(correct)
            predictions.append(predicted)

            # Faithfulness
            answer_text = f"The answer is {options[predicted]}"
            faith = faith_checker.check(answer_text, context)
            faith_scores.append(faith["score"])

            status = "OK" if predicted == correct else "MISS"
            print(f"  [{i+1:3d}] {status} | Q: {question[:60]}... | Pred: {predicted} | GT: {correct}")

        # Calculate metrics
        mrr = evaluator.calculate_mrr(ranked_lists, ground_truths)
        top1 = evaluator.calculate_top_k_accuracy(ranked_lists, ground_truths, k=1)
        top3 = evaluator.calculate_top_k_accuracy(ranked_lists, ground_truths, k=3)
        accuracy = evaluator.calculate_accuracy(predictions, ground_truths)
        avg_faith = sum(faith_scores) / len(faith_scores) if faith_scores else 0

        print("\n" + "=" * 50)
        print("BENCHMARK RESULTS")
        print("=" * 50)
        print(f"  MRR:             {mrr*100:.1f}%  (target: >75%)")
        print(f"  Top-1 Accuracy:  {top1*100:.1f}%  (target: >80%)")
        print(f"  Top-3 Accuracy:  {top3*100:.1f}%  (target: >85%)")
        print(f"  Accuracy:        {accuracy*100:.1f}%  (target: >80%)")
        print(f"  Faithfulness:    {avg_faith*100:.1f}%  (target: >90%)")
        print(f"  Questions:       {len(samples)}")
        print("=" * 50)

        return {
            "mrr": mrr, "top1": top1, "top3": top3,
            "accuracy": accuracy, "faithfulness": avg_faith
        }

    except Exception as e:
        print(f"Error: {e}")
        print("Make sure the FAISS index is built. Start the API server first.")
        raise


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    asyncio.run(run_benchmark(n))
