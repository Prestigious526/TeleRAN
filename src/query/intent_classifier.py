"""
Intent classification for routing queries to specialized handlers.
"""
import re


class TelecomIntentClassifier:
    """Classifies telecom query intent using keyword patterns."""

    INTENTS = {
        "ROOT_CAUSE_ANALYSIS": {
            "keywords": [
                "why", "cause", "reason", "failure", "alarm", "degraded",
                "outage", "dropped", "handover fail", "alm-", "root cause",
                "rca", "fault", "error", "down", "issue"
            ],
            "weight": 1.0
        },
        "ANOMALY_DETECTION": {
            "keywords": [
                "anomaly", "unusual", "spike", "drop", "threshold",
                "kpi", "prb utilization", "bler", "sinr", "degradation",
                "abnormal", "detect", "throughput drop", "cqi"
            ],
            "weight": 1.0
        },
        "SPEC_QNA": {
            "keywords": [
                "what is", "define", "explain", "according to", "3gpp",
                "specification", "procedure", "parameter", "ts 38",
                "ts 36", "release", "standard", "protocol", "harq",
                "rrc", "pdcp", "rlc", "mac layer", "how does"
            ],
            "weight": 0.9
        },
        "OPTIMIZATION": {
            "keywords": [
                "optimize", "improve", "tune", "configure", "best practice",
                "antenna tilt", "power control", "handover parameter",
                "capacity", "coverage", "load balancing", "mlb", "mro"
            ],
            "weight": 1.0
        }
    }

    INTENT_LABELS = {
        "ROOT_CAUSE_ANALYSIS": "Root Cause Analysis",
        "ANOMALY_DETECTION": "Anomaly Detection",
        "SPEC_QNA": "3GPP Spec QnA",
        "OPTIMIZATION": "Network Optimization"
    }

    def classify(self, query):
        """Classify query intent. Returns (intent_key, confidence, label)."""
        q = query.lower()
        scores = {}
        for intent, config in self.INTENTS.items():
            hits = sum(1 for kw in config["keywords"] if kw in q)
            scores[intent] = hits * config["weight"]

        if max(scores.values()) == 0:
            return "SPEC_QNA", 0.3, "3GPP Spec QnA"

        best = max(scores, key=scores.get)
        total = sum(scores.values())
        confidence = scores[best] / total if total > 0 else 0.5
        return best, round(confidence, 2), self.INTENT_LABELS[best]
