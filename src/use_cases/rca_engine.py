"""
Root Cause Analysis engine with multi-step reasoning.
"""


class RCAEngine:
    """Multi-step RCA for RAN alarms and KPI degradations."""

    def __init__(self, retriever, reranker, llm):
        self.retriever = retriever
        self.reranker = reranker
        self.llm = llm

    async def analyze(self, query, top_k=5):
        """Run multi-step RCA retrieval and generation."""
        from src.generation.prompt_templates import get_prompt

        # Step 1: Retrieve alarm/failure docs
        alarm_results = self.retriever.retrieve(f"{query} alarm cause failure", k=top_k * 2)

        # Step 2: Retrieve KPI correlation docs
        kpi_results = self.retriever.retrieve(f"{query} KPI threshold degradation", k=top_k)

        # Step 3: Retrieve resolution docs
        fix_results = self.retriever.retrieve(f"{query} resolution fix procedure", k=top_k)

        # Merge and deduplicate
        all_results = self._deduplicate(alarm_results + kpi_results + fix_results)

        # Re-rank
        if self.reranker and all_results:
            all_results = self.reranker.rerank(query, all_results, top_k=top_k)

        # Generate RCA
        prompt = get_prompt("ROOT_CAUSE_ANALYSIS", query, all_results)
        answer = await self.llm.generate(prompt, max_tokens=1024)

        return {
            "answer": answer,
            "sources": all_results,
            "intent": "ROOT_CAUSE_ANALYSIS",
            "steps": ["alarm_retrieval", "kpi_correlation", "resolution_lookup"]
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
