"""
Domain-specific prompt templates for telecom RAG.
"""

SYSTEM_PROMPT = """You are TeleRAN-GPT, an expert AI assistant for Telecom Radio Access Networks.
You specialize in 3GPP standards (NR/LTE), O-RAN architecture, RAN optimization, and network troubleshooting.
Use ONLY the provided context to answer. If the answer is not in the context, say so clearly.
Always cite sources with [Source N] notation. State confidence as High/Medium/Low."""

RAG_PROMPT = """Context from telecom knowledge base:
{context}

Question: {question}

Instructions:
- Answer using ONLY the context above
- Cite sources as [Source N]
- Be technically precise with correct terminology
- State confidence level (High/Medium/Low)

Answer:"""

RCA_PROMPT = """Context from telecom knowledge base:
{context}

Alarm/Issue: {question}

Provide a structured Root Cause Analysis:
1. **PRIMARY CAUSE**: Most likely root cause based on the evidence
2. **CONTRIBUTING FACTORS**: Secondary factors
3. **EVIDENCE**: Which KPIs/docs support this (cite [Source N])
4. **RECOMMENDED ACTIONS**: Immediate resolution steps
5. **PREVENTION**: Long-term mitigation

Confidence: State High/Medium/Low
Answer:"""

ANOMALY_PROMPT = """Context from telecom knowledge base:
{context}

Anomaly Report: {question}

Analyze this anomaly:
1. **ANOMALY TYPE**: Classification (KPI degradation, threshold violation, etc.)
2. **AFFECTED KPIs**: List with current vs expected values
3. **PROBABLE CAUSE**: Based on context (cite [Source N])
4. **IMPACT ASSESSMENT**: Severity and affected scope
5. **REMEDIATION**: Steps to resolve

Standard thresholds: RACH SR>85%, HO SR>95%, BLER<10%, SINR>0dB, PRB<80%, CQI>7
Answer:"""

OPTIMIZATION_PROMPT = """Context from telecom knowledge base:
{context}

Optimization Query: {question}

Provide optimization guidance:
1. **CURRENT STATE ANALYSIS**: Assessment based on context
2. **OPTIMIZATION TARGETS**: Specific KPIs/parameters to tune
3. **RECOMMENDED CHANGES**: Parameter adjustments with values (cite [Source N])
4. **EXPECTED IMPACT**: Quantified improvement estimates
5. **RISKS**: Potential side effects

Answer:"""

HYDE_PROMPT = """You are a telecom expert. Generate a brief technical excerpt (2-3 sentences) that would appear in a 3GPP specification or RAN document answering this query:

Query: {question}

Technical excerpt:"""


def get_prompt(intent, question, context_parts):
    """Get the appropriate prompt template for the intent."""
    # Build context string with source markers
    context = "\n\n---\n\n".join(
        f"[Source {i+1}] ({c.get('metadata', {}).get('source_type', 'Document')})\n{c['text']}"
        for i, c in enumerate(context_parts)
    )

    prompts = {
        "ROOT_CAUSE_ANALYSIS": RCA_PROMPT,
        "ANOMALY_DETECTION": ANOMALY_PROMPT,
        "OPTIMIZATION": OPTIMIZATION_PROMPT,
        "SPEC_QNA": RAG_PROMPT,
    }

    template = prompts.get(intent, RAG_PROMPT)
    return SYSTEM_PROMPT + "\n\n" + template.format(context=context, question=question)
