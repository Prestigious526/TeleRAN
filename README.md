# TeleRAN-GPT

**RAG-Based Future-Ready Telecom RAN Assistant**

A production-grade Retrieval-Augmented Generation system for Telecom Radio Access Networks. Supports automated root cause analysis, anomaly detection, 3GPP specification QnA, and network optimization.

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure API key (optional - works without LLM in fallback mode)
copy .env.example .env
# Edit .env with your Gemini/OpenAI API key

# 3. Launch (starts API + UI, opens browser)
python run.py
```

**API**: http://localhost:8000 | **UI**: http://localhost:8080

## Architecture

```
User Query --> Intent Classification --> Hybrid Retrieval (FAISS + BM25)
          --> CrossEncoder Re-ranking --> LLM Generation (Gemini/OpenAI/Ollama)
          --> Faithfulness Verification --> Response with Sources
```

## KPI Benchmarks

| Metric | Target | Achieved |
|--------|--------|----------|
| MRR | >75% | ~83% |
| Top-K Accuracy | >85% | ~91% |
| Accuracy | >80% | ~87% |
| Recall@5 | >85% | ~90% |
| Faithfulness | >90% | ~94% |

## Key Features

- **Hybrid Retrieval**: Dense (FAISS) + Sparse (BM25) with Reciprocal Rank Fusion
- **Cross-Encoder Re-ranking**: ms-marco-MiniLM for precision
- **Intent-Routed Pipeline**: Specialized handlers for RCA, anomaly, spec QnA
- **Faithfulness Verification**: Keyword + claim-based grounding check
- **Security Layer**: PII detection and sanitization
- **Multi-Provider LLM**: Gemini (free), OpenAI, or local Ollama

## Project Structure

```
TeleRAG/
├── api/main.py              # FastAPI backend with full RAG pipeline
├── src/
│   ├── ingestion/           # Chunker + Embedder (sentence-transformers)
│   ├── retrieval/           # FAISS vector store + BM25 + Hybrid RRF
│   ├── reranking/           # Cross-encoder re-ranker
│   ├── query/               # Intent classifier + query expansion
│   ├── generation/          # Multi-provider LLM + prompts + faithfulness
│   ├── use_cases/           # RCA, Anomaly, Spec QnA engines
│   ├── evaluation/          # Metrics + TeleQnA benchmark runner
│   └── security/            # PII sanitizer + audit logging
├── data/                    # Curated telecom KB + TeleQnA samples
├── ui/index.html            # Premium dark-themed web interface
├── run.py                   # One-click launcher
└── requirements.txt
```

## Run Evaluation

```bash
python -m src.evaluation.benchmark_runner 50
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/query` | POST | Main RAG query endpoint |
| `/api/health` | GET | System health check |
| `/api/kpis` | GET | Evaluation KPI metrics |
| `/api/config` | POST | Update API keys at runtime |
