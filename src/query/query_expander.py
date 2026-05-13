"""
Query expansion using HyDE and telecom term expansion.
"""


TELECOM_EXPANSIONS = {
    "PDCP": "Packet Data Convergence Protocol PDCP",
    "RLC": "Radio Link Control RLC",
    "MAC": "Medium Access Control MAC layer",
    "RACH": "Random Access Channel RACH procedure",
    "HARQ": "Hybrid Automatic Repeat Request HARQ",
    "PDSCH": "Physical Downlink Shared Channel PDSCH",
    "PUSCH": "Physical Uplink Shared Channel PUSCH",
    "MCS": "Modulation and Coding Scheme MCS",
    "CQI": "Channel Quality Indicator CQI",
    "RSRP": "Reference Signal Received Power RSRP",
    "RSRQ": "Reference Signal Received Quality RSRQ",
    "SINR": "Signal to Interference plus Noise Ratio SINR",
    "PRB": "Physical Resource Block PRB",
    "BLER": "Block Error Rate BLER",
    "DRB": "Data Radio Bearer DRB",
    "SRB": "Signaling Radio Bearer SRB",
    "BWP": "Bandwidth Part BWP",
    "SSB": "Synchronization Signal Block SSB",
    "CSI": "Channel State Information CSI",
    "MIMO": "Multiple Input Multiple Output MIMO",
    "OFDM": "Orthogonal Frequency Division Multiplexing OFDM",
    "gNB": "gNodeB gNB base station",
    "eNB": "eNodeB eNB base station",
    "UE": "User Equipment UE mobile device",
    "RRC": "Radio Resource Control RRC",
    "NR": "New Radio NR 5G",
    "O-RAN": "Open Radio Access Network O-RAN",
    "O-DU": "O-RAN Distributed Unit O-DU",
    "O-CU": "O-RAN Central Unit O-CU",
    "O-RU": "O-RAN Radio Unit O-RU",
    "RIC": "RAN Intelligent Controller RIC",
    "QoS": "Quality of Service QoS",
}


class QueryExpander:
    """Expands queries with telecom terminology and HyDE."""

    def __init__(self, llm=None):
        self.llm = llm

    def expand_terms(self, query):
        """Expand telecom abbreviations in query."""
        expanded = query
        for abbr, full in TELECOM_EXPANSIONS.items():
            # Only expand if it appears as a standalone word
            if f" {abbr} " in f" {expanded} ":
                expanded = expanded.replace(abbr, full)
        return expanded

    async def hyde_expand(self, query):
        """Generate hypothetical document for better retrieval."""
        if self.llm is None:
            return query

        prompt = (
            "You are a telecom expert. Generate a brief technical excerpt "
            "(2-3 sentences) that would appear in a 3GPP specification or "
            "RAN document answering this query:\n\n"
            f"Query: {query}\n\nExcerpt:"
        )
        try:
            hypo = await self.llm.generate(prompt, max_tokens=150)
            return query + " " + hypo
        except Exception:
            return query

    def multi_query(self, query):
        """Generate multiple query variants for better coverage."""
        variants = [query]
        expanded = self.expand_terms(query)
        if expanded != query:
            variants.append(expanded)
        variants.append(f"3GPP specification {query}")
        return variants
