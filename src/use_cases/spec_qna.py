"""
3GPP Specification QnA module with multi-query retrieval.
"""


class SpecQnAModule:
    """Handles technical queries about 3GPP/O-RAN specifications."""

    def __init__(self, retriever, reranker, llm):
        self.retriever = retriever
        self.reranker = reranker
        self.llm = llm

    async def answer(self, query, top_k=5):
        """Answer a spec question with multi-query retrieval."""
        from src.generation.prompt_templates import get_prompt
        from src.query.query_expander import QueryExpander

        expander = QueryExpander()
        queries = expander.multi_query(query)

        # Multi-query retrieval
        all_results = []
        for q in queries:
            results = self.retriever.retrieve(q, k=top_k)
            all_results.extend(results)

        # Deduplicate
        unique = self._deduplicate(all_results)

        # Re-rank
        if self.reranker and unique:
            unique = self.reranker.rerank(query, unique, top_k=top_k)

        prompt = get_prompt("SPEC_QNA", query, unique)
        answer = await self.llm.generate(prompt, max_tokens=1024)

        return {
            "answer": answer,
            "sources": unique,
            "intent": "SPEC_QNA",
            "queries_used": queries
        }

    def _deduplicate(self, results):
        seen = set()
        unique = []
        for r in results:
            key = r["text"][:100]
            if key not in seen:
                seen.add(key)
                unique.append(r)
        return unique
