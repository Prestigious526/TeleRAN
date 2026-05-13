"""
Anomaly detection engine combining statistical analysis with RAG.
"""
import numpy as np


class AnomalyDetector:
    """Statistical + RAG-augmented anomaly detection."""

    KPI_THRESHOLDS = {
        "RACH_SR": {"min": 0.85, "unit": "%", "name": "RACH Success Rate"},
        "SINR": {"min": 0, "unit": "dB", "name": "SINR"},
        "PRB_DL_util": {"max": 0.80, "unit": "%", "name": "PRB DL Utilization"},
        "HO_SR": {"min": 0.95, "unit": "%", "name": "Handover Success Rate"},
        "BLER": {"max": 0.10, "unit": "%", "name": "Block Error Rate"},
        "Throughput_DL": {"min": 50, "unit": "Mbps", "name": "DL Throughput"},
        "CQI": {"min": 7, "unit": "", "name": "Channel Quality Indicator"},
        "RSRP": {"min": -100, "unit": "dBm", "name": "RSRP"},
    }

    def __init__(self, retriever, reranker, llm):
        self.retriever = retriever
        self.reranker = reranker
        self.llm = llm

    async def analyze(self, query, top_k=5):
        """Analyze anomaly query with retrieval."""
        from src.generation.prompt_templates import get_prompt

        # Retrieve relevant docs about the anomaly
        results = self.retriever.retrieve(query, k=top_k * 2)
        kpi_docs = self.retriever.retrieve(
            f"{query} KPI threshold anomaly detection", k=top_k
        )

        all_results = self._deduplicate(results + kpi_docs)
        if self.reranker and all_results:
            all_results = self.reranker.rerank(query, all_results, top_k=top_k)

        prompt = get_prompt("ANOMALY_DETECTION", query, all_results)
        answer = await self.llm.generate(prompt, max_tokens=1024)

        return {
            "answer": answer,
            "sources": all_results,
            "intent": "ANOMALY_DETECTION",
            "thresholds": self.KPI_THRESHOLDS
        }

    def detect_statistical(self, kpi_values, kpi_name, window=24):
        """Detect anomalies in a KPI time series using z-score."""
        if len(kpi_values) < 5:
            return {"anomaly": False, "reason": "Insufficient data"}

        values = np.array(kpi_values)
        mean = np.mean(values)
        std = np.std(values)
        if std == 0:
            return {"anomaly": False, "z_score": 0}

        current = values[-1]
        z_score = abs(current - mean) / std
        threshold_violated = False

        if kpi_name in self.KPI_THRESHOLDS:
            th = self.KPI_THRESHOLDS[kpi_name]
            if "min" in th and current < th["min"]:
                threshold_violated = True
            if "max" in th and current > th["max"]:
                threshold_violated = True

        severity = "CRITICAL" if z_score > 4 else "HIGH" if z_score > 3 else "MEDIUM" if z_score > 2.5 else "LOW"

        return {
            "anomaly": z_score > 2.5 or threshold_violated,
            "z_score": round(float(z_score), 2),
            "current": float(current),
            "mean": round(float(mean), 2),
            "std": round(float(std), 2),
            "threshold_violated": threshold_violated,
            "severity": severity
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
