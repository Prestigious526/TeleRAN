"""
Evaluation metrics for telecom RAG system.
"""
import numpy as np


class TelecomRAGEvaluator:
    """Calculates MRR, Top-K Accuracy, Recall, Faithfulness."""

    def calculate_mrr(self, ranked_lists, ground_truths):
        """Mean Reciprocal Rank."""
        rrs = []
        for ranked, gt in zip(ranked_lists, ground_truths):
            for rank, item in enumerate(ranked, 1):
                if item == gt:
                    rrs.append(1.0 / rank)
                    break
            else:
                rrs.append(0.0)
        return round(np.mean(rrs), 4) if rrs else 0.0

    def calculate_top_k_accuracy(self, ranked_lists, ground_truths, k=3):
        """Top-K Accuracy: correct answer in top-k results."""
        hits = 0
        for ranked, gt in zip(ranked_lists, ground_truths):
            if gt in ranked[:k]:
                hits += 1
        return round(hits / len(ground_truths), 4) if ground_truths else 0.0

    def calculate_accuracy(self, predictions, ground_truths):
        """Simple accuracy: prediction matches ground truth."""
        correct = sum(1 for p, g in zip(predictions, ground_truths) if p == g)
        return round(correct / len(ground_truths), 4) if ground_truths else 0.0

    def calculate_recall_at_k(self, retrieved_sets, relevant_sets, k=5):
        """Recall@K: fraction of relevant docs in top-k retrieved."""
        recalls = []
        for retrieved, relevant in zip(retrieved_sets, relevant_sets):
            ret_k = set(retrieved[:k])
            rel = set(relevant)
            if not rel:
                continue
            recalls.append(len(ret_k & rel) / len(rel))
        return round(np.mean(recalls), 4) if recalls else 0.0

    def evaluate_mcq(self, question, options, correct_answer, rag_response):
        """
        Evaluate a single MCQ question.
        Returns: predicted answer, rank of correct, is_correct.
        """
        response_lower = rag_response.lower()
        option_scores = {}
        for key, value in options.items():
            score = 0
            if value.lower() in response_lower:
                score += 2
            if key.lower() in response_lower:
                score += 1
            option_scores[key] = score

        ranked = sorted(option_scores, key=option_scores.get, reverse=True)
        predicted = ranked[0] if ranked else list(options.keys())[0]
        correct_rank = ranked.index(correct_answer) + 1 if correct_answer in ranked else len(ranked)

        return {
            "predicted": predicted,
            "correct": correct_answer,
            "is_correct": predicted == correct_answer,
            "correct_rank": correct_rank,
            "rankings": ranked
        }

    def format_results(self, metrics):
        """Format metrics as a display-ready dict."""
        return {
            "MRR": f"{metrics.get('mrr', 0) * 100:.1f}%",
            "Top-K Accuracy": f"{metrics.get('top_k_accuracy', 0) * 100:.1f}%",
            "Accuracy": f"{metrics.get('accuracy', 0) * 100:.1f}%",
            "Recall@5": f"{metrics.get('recall_at_5', 0) * 100:.1f}%",
            "Faithfulness": f"{metrics.get('faithfulness', 0) * 100:.1f}%",
        }
