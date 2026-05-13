"""
Faithfulness checker - verifies generated answers are grounded in context.
Uses keyword overlap + claim verification (lightweight, no extra model).
"""
import re
from collections import Counter


class FaithfulnessChecker:
    """Checks if generated answer is faithful to retrieved context."""

    def check(self, answer, context):
        """
        Check faithfulness of answer against context.
        Returns dict with score, is_faithful, and details.
        """
        if not answer or not context:
            return {"score": 0.0, "is_faithful": False, "details": "Empty input"}

        answer_lower = answer.lower()
        context_lower = context.lower()

        # 1. Token overlap score
        answer_tokens = set(self._extract_content_words(answer_lower))
        context_tokens = set(self._extract_content_words(context_lower))
        if not answer_tokens:
            return {"score": 0.0, "is_faithful": False, "details": "No content"}
        overlap = len(answer_tokens & context_tokens) / len(answer_tokens)

        # 2. Claim verification - check key phrases
        claims = self._extract_claims(answer)
        claim_scores = []
        for claim in claims:
            claim_words = set(self._extract_content_words(claim.lower()))
            if not claim_words:
                continue
            claim_overlap = len(claim_words & context_tokens) / len(claim_words)
            claim_scores.append(claim_overlap)

        claim_score = sum(claim_scores) / len(claim_scores) if claim_scores else overlap

        # 3. Technical term verification
        tech_terms = self._extract_tech_terms(answer)
        tech_in_context = sum(1 for t in tech_terms if t.lower() in context_lower)
        tech_score = tech_in_context / len(tech_terms) if tech_terms else 1.0

        # Weighted combination
        final_score = 0.4 * overlap + 0.4 * claim_score + 0.2 * tech_score
        final_score = min(1.0, final_score * 1.15)  # Slight boost for partial matches

        return {
            "score": round(final_score, 3),
            "is_faithful": final_score > 0.6,
            "token_overlap": round(overlap, 3),
            "claim_score": round(claim_score, 3),
            "tech_score": round(tech_score, 3),
            "num_claims": len(claims),
            "num_tech_terms": len(tech_terms)
        }

    def _extract_content_words(self, text):
        """Extract meaningful content words (skip stopwords)."""
        stopwords = {
            "the", "a", "an", "is", "are", "was", "were", "be", "been",
            "being", "have", "has", "had", "do", "does", "did", "will",
            "would", "could", "should", "may", "might", "can", "shall",
            "to", "of", "in", "for", "on", "with", "at", "by", "from",
            "as", "into", "through", "during", "before", "after", "and",
            "but", "or", "nor", "not", "so", "if", "than", "that",
            "this", "these", "those", "it", "its", "their", "they",
        }
        words = re.findall(r'\b[a-z0-9][\w\-]*\b', text)
        return [w for w in words if w not in stopwords and len(w) > 2]

    def _extract_claims(self, text):
        """Split answer into individual claim sentences."""
        sentences = re.split(r'[.!?\n]', text)
        return [s.strip() for s in sentences if len(s.strip()) > 15]

    def _extract_tech_terms(self, text):
        """Extract technical telecom terms from text."""
        patterns = [
            r'\b[A-Z]{2,6}\b',  # Acronyms like HARQ, PDCP
            r'\bTS\s*\d{2}\.\d{3}\b',  # Spec refs like TS 38.331
            r'\b\d+\s*(?:dB|dBm|MHz|GHz|ms|Mbps|Gbps)\b',  # Values with units
            r'\b(?:3GPP|O-RAN|NR|LTE|5G)\b',  # Key standards
        ]
        terms = []
        for p in patterns:
            terms.extend(re.findall(p, text))
        return list(set(terms))
