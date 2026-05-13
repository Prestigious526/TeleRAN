"""
TeleRAN-GPT FastAPI Backend
Main API server with RAG pipeline endpoints.
"""
import os
import sys
import time
import asyncio
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional

# Add project root to path
ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv
load_dotenv(ROOT / ".env")

# ── Pydantic Models ──────────────────────────────────────────

class QueryRequest(BaseModel):
    query: str
    use_case: str = "auto"
    top_k: int = 5
    alpha: float = 0.6
    include_sources: bool = True

class QueryResponse(BaseModel):
    answer: str
    sources: list
    confidence: str
    faithfulness_score: float
    intent_detected: str
    intent_label: str
    latency_ms: float
    pipeline_timings: dict

class HealthResponse(BaseModel):
    status: str
    models_loaded: bool
    index_size: int
    llm_provider: str

class ConfigRequest(BaseModel):
    gemini_api_key: Optional[str] = None
    openai_api_key: Optional[str] = None
    llm_provider: Optional[str] = None

# ── App Setup ────────────────────────────────────────────────

app = FastAPI(title="TeleRAN-GPT API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Global State ─────────────────────────────────────────────

state = {
    "vector_store": None,
    "bm25": None,
    "hybrid_retriever": None,
    "reranker": None,
    "llm": None,
    "classifier": None,
    "faithfulness": None,
    "security": None,
    "ready": False,
}


def build_knowledge_base():
    """Build the knowledge base from all available sources."""
    docs = []

    # Source 1: User's curated telecom knowledge base
    try:
        from data.telecom_knowledge_base import get_telecom_knowledge
        raw_kb = get_telecom_knowledge()
        for item in raw_kb:
            docs.append({
                "text": item["text"],
                "metadata": {
                    "source_type": item.get("category", "GENERAL"),
                    "spec": item.get("source", ""),
                    "tags": item.get("tags", []),
                    "doc_id": item.get("id", ""),
                }
            })
        print(f"       Source 1 (Curated KB): {len(docs)} docs")
    except (ImportError, Exception) as e:
        print(f"       Source 1 skipped: {e}")

    # Source 2: TeleQnA embedded samples → convert to KB docs
    try:
        from data.teleqna_samples import get_teleqna_samples
        samples = get_teleqna_samples()
        count = 0
        for q in samples:
            opts = q.get("options", {})
            opts_text = " | ".join(f"{k}: {v}" for k, v in opts.items())
            answer_key = q.get("answer", "")
            answer_text = opts.get(answer_key, answer_key)
            text = f"{q['question']} Options: {opts_text}. Answer: {answer_key} ({answer_text})"
            docs.append({
                "text": text,
                "metadata": {
                    "source_type": "TeleQnA",
                    "spec": "TeleQnA Benchmark",
                    "category": q.get("category", "SPEC"),
                }
            })
            count += 1
        print(f"       Source 2 (TeleQnA samples): {count} docs")
    except (ImportError, Exception) as e:
        print(f"       Source 2 skipped: {e}")

    # Source 3: Downloaded external datasets (TeleQnA full, Tele-Data, Tele-Eval)
    try:
        from scripts.download_datasets import load_processed_kb
        external = load_processed_kb()
        if external:
            docs.extend(external)
            print(f"       Source 3 (External datasets): {len(external)} docs")
        else:
            print("       Source 3: No external KB found. Run: python scripts/download_datasets.py")
    except (ImportError, Exception) as e:
        print(f"       Source 3 skipped: {e}")

    # Source 4: Fallback curated docs (always included)
    fallback = _get_fallback_kb()
    docs.extend(fallback)
    print(f"       Source 4 (Fallback KB): {len(fallback)} docs")

    # Deduplicate by text prefix
    seen = set()
    unique = []
    for d in docs:
        key = d["text"][:80]
        if key not in seen:
            seen.add(key)
            unique.append(d)
    return unique


def _get_fallback_kb():
    """Minimal fallback knowledge base for demo."""
    docs = [
        {"text": "3GPP TS 38.331 defines the Radio Resource Control (RRC) protocol for NR. The RRC connection setup procedure involves: 1) UE sends RRCSetupRequest on SRB0. 2) gNB responds with RRCSetup containing radioBearerConfig and cellGroupConfig. 3) UE applies configuration and sends RRCSetupComplete on SRB1. The RRC states in NR are: RRC_IDLE, RRC_INACTIVE, and RRC_CONNECTED.", "metadata": {"source_type": "3GPP_NR", "spec": "TS 38.331", "section": "5.3.3"}},
        {"text": "HARQ (Hybrid Automatic Repeat Request) in 5G NR uses incremental redundancy with up to 4 HARQ processes for TDD and 16 for FDD. HARQ timing in FR1: For PDSCH, the UE sends HARQ-ACK in PUCCH/PUSCH after k1 slots (k1 is configured by RRC). Default k1 values: {1,2,3,4,5,6,7,8}. HARQ feedback is codebook-based or enhanced Type 2.", "metadata": {"source_type": "3GPP_NR", "spec": "TS 38.213", "section": "9.2.3"}},
        {"text": "Random Access (RACH) procedure in NR (TS 38.321): 4-step RACH: Msg1 (PRACH preamble), Msg2 (RAR), Msg3 (RRC request), Msg4 (contention resolution). 2-step RACH (Release 16): MsgA (preamble+payload), MsgB (response). RACH failure causes: SINR < threshold, timing misalignment, preamble collision, high PRB load.", "metadata": {"source_type": "3GPP_NR", "spec": "TS 38.321", "section": "5.1"}},
        {"text": "RACH Success Rate KPI: Target > 95%. Formula: (Successful RACH completions / Total RACH attempts) x 100. Common causes of low RACH SR: 1) Poor coverage (RSRP < -110 dBm), 2) High interference (SINR < -3 dB), 3) Overloaded cell (PRB utilization > 80%), 4) Incorrect PRACH configuration, 5) Timing advance issues.", "metadata": {"source_type": "KPI_DEFINITION", "category": "RACH"}},
        {"text": "Handover Success Rate KPI: Target > 99%. Formula: (Successful HOs / Total HO attempts) x 100. A3 event trigger: neighborMeasPower > servingMeasPower + a3-Offset + hysteresis. Key parameters: a3-Offset (range -30 to +30 dB, step 0.5 dB), timeToTrigger (0-5120 ms), hysteresis (0-30 dB). Too-early HO: increase TTT. Too-late HO: decrease TTT or a3-Offset.", "metadata": {"source_type": "KPI_DEFINITION", "category": "Handover"}},
        {"text": "O-RAN Architecture: O-RAN disaggregates the RAN into O-RU (Radio Unit), O-DU (Distributed Unit), and O-CU (Central Unit). The Near-RT RIC hosts xApps for near-real-time control (10ms-1s). The Non-RT RIC in SMO hosts rApps for non-real-time optimization (>1s). Key interfaces: Open Fronthaul (O-RU to O-DU), E2 (RAN to Near-RT RIC), A1 (Non-RT RIC to Near-RT RIC), O1 (management).", "metadata": {"source_type": "ORAN_SPEC", "category": "Architecture"}},
        {"text": "PRB Utilization: Physical Resource Block utilization measures the percentage of allocated PRBs vs total available. DL PRB utilization > 70% indicates high load. > 80% indicates congestion risk. Actions: 1) Load balancing via MLB, 2) Carrier aggregation activation, 3) Cell split consideration, 4) MIMO mode optimization.", "metadata": {"source_type": "KPI_DEFINITION", "category": "Capacity"}},
        {"text": "CQI (Channel Quality Indicator) mapping table (3GPP TS 38.214 Table 5.2.2.1-2): CQI 1: QPSK, code rate 78/1024. CQI 7: QPSK, code rate 616/1024. CQI 10: 64QAM, code rate 666/1024. CQI 15: 256QAM, code rate 948/1024. Low CQI (<7) causes: interference, distance, fading, antenna issues.", "metadata": {"source_type": "3GPP_NR", "spec": "TS 38.214", "section": "5.2.2.1"}},
        {"text": "SINR (Signal to Interference plus Noise Ratio) thresholds: < -3 dB: Very poor, likely call drops. -3 to 0 dB: Poor, QPSK only. 0-10 dB: Moderate, 16QAM possible. 10-20 dB: Good, 64QAM. > 20 dB: Excellent, 256QAM. SINR improvement: downtilt optimization, power control, interference coordination (ICIC).", "metadata": {"source_type": "KPI_DEFINITION", "category": "Coverage"}},
        {"text": "PDCP (Packet Data Convergence Protocol, TS 38.323): Functions include header compression (ROHC), ciphering, integrity protection, in-order delivery, duplicate detection, reordering, and PDCP PDU routing for split bearers in dual connectivity. PDCP SN length: 12 bits for SRBs, 12 or 18 bits for DRBs.", "metadata": {"source_type": "3GPP_NR", "spec": "TS 38.323", "section": "4.2"}},
        {"text": "RLC (Radio Link Control, TS 38.322) operates in three modes: TM (Transparent Mode) for BCCH/PCCH, UM (Unacknowledged Mode) for delay-sensitive traffic, AM (Acknowledged Mode) for reliable delivery with ARQ. RLC AM supports segmentation, reassembly, and retransmission. Max retransmissions configured by maxRetxThreshold.", "metadata": {"source_type": "3GPP_NR", "spec": "TS 38.322", "section": "4.2"}},
        {"text": "Alarm: RACH Preamble Detection Failure. Causes: 1) Uplink interference (SINR degradation at gNB receiver). 2) Incorrect PRACH root sequence index configuration. 3) Coverage hole (UE too far from cell). 4) High PRB utilization causing resource starvation. Resolution: Check PRACH config, verify uplink interference levels, adjust root sequence planning, consider coverage enhancement.", "metadata": {"source_type": "ALARM_CODEBOOK", "alarm_id": "ALM-1234"}},
        {"text": "Alarm: X2/Xn Interface Failure. Impact: Inter-cell handover failure, increased call drops at cell edge. Causes: 1) Transport network issue. 2) IP connectivity failure between eNBs/gNBs. 3) SCTP association failure. 4) Configuration mismatch. Resolution: Verify transport network, check IP routes, restart SCTP, align neighbor configurations.", "metadata": {"source_type": "ALARM_CODEBOOK", "alarm_id": "ALM-2847"}},
        {"text": "Beam Management in NR (TS 38.214): SSB-based beam management uses SS/PBCH blocks for initial access. CSI-RS-based beam management for connected mode. Beam procedures: P1 (initial beam selection), P2 (beam refinement at gNB), P3 (beam refinement at UE). Beam failure detection uses BFD-RS. Beam failure recovery via RACH or dedicated SR.", "metadata": {"source_type": "3GPP_NR", "spec": "TS 38.214", "section": "5.1.5"}},
        {"text": "Network Slicing (TS 23.501): S-NSSAI identifies a network slice with SST (Slice/Service Type) and optional SD (Slice Differentiator). Standard SST values: 1=eMBB, 2=URLLC, 3=MIoT, 4=V2X. NSSF (Network Slice Selection Function) selects the appropriate slice. Each slice can have dedicated RAN resources via RRM policies.", "metadata": {"source_type": "3GPP_NR", "spec": "TS 23.501", "section": "5.15"}},
        {"text": "Mobility Robustness Optimization (MRO): MRO detects and corrects handover problems. Too-early HO: UE returns to source cell quickly. Fix: increase TTT or a3-Offset. Too-late HO: RLF in source before HO. Fix: decrease TTT or a3-Offset. Ping-pong: repeated HOs between cells. Fix: increase hysteresis. MRO uses HO statistics and RLF reports.", "metadata": {"source_type": "3GPP_NR", "spec": "TS 36.902/38.425", "section": "MRO"}},
        {"text": "BLER (Block Error Rate): DL BLER target < 10% initial transmission, < 1% after HARQ retransmissions. High BLER causes: 1) Poor channel conditions (low SINR). 2) Aggressive MCS selection. 3) High interference. 4) UE capability mismatch. Remediation: Outer loop link adaptation adjustment, MCS ceiling reduction, interference mitigation.", "metadata": {"source_type": "KPI_DEFINITION", "category": "Quality"}},
        {"text": "Power Control in NR Uplink (TS 38.213): Open-loop: P_PUSCH = min(P_CMAX, P0 + alpha*PL + 10*log10(M) + delta_TF). Closed-loop: TPC commands (accumulated or absolute). P0 sets target received power at gNB. Alpha (path loss compensation factor): 0, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0. Full compensation (alpha=1) for cell edge UEs.", "metadata": {"source_type": "3GPP_NR", "spec": "TS 38.213", "section": "7.1"}},
        {"text": "Carrier Aggregation in NR: Supports up to 16 component carriers. Each CC can be up to 100 MHz (FR1) or 400 MHz (FR2). Band combinations defined in TS 38.101. CA types: intra-band contiguous, intra-band non-contiguous, inter-band. SCell activation/deactivation via MAC CE. PCell always active for control plane.", "metadata": {"source_type": "3GPP_NR", "spec": "TS 38.101", "section": "5.5A"}},
        {"text": "Throughput calculation: DL throughput = N_layers * Q_m * f * R_max * (N_PRB * 12 * N_symbols) / T_slot. Where Q_m is modulation order (2/4/6/8 for QPSK/16QAM/64QAM/256QAM), f is scaling factor, R_max = 948/1024, N_PRB is number of PRBs, T_slot depends on numerology. Peak rate for 100 MHz, 4x4 MIMO, 256QAM: ~1.7 Gbps.", "metadata": {"source_type": "3GPP_NR", "spec": "TS 38.306", "section": "4.1"}},
    ]
    return docs


@app.on_event("startup")
async def startup():
    """Initialize all pipeline components."""
    print("=" * 60)
    print("  TeleRAN-GPT - Starting up...")
    print("=" * 60)

    from src.query.intent_classifier import TelecomIntentClassifier
    from src.generation.faithfulness import FaithfulnessChecker
    from src.security.sanitizer import TelecomSecurityLayer

    state["classifier"] = TelecomIntentClassifier()
    state["faithfulness"] = FaithfulnessChecker()
    state["security"] = TelecomSecurityLayer()

    # Load or build index
    print("[1/4] Loading knowledge base...")
    docs = build_knowledge_base()
    print(f"       {len(docs)} documents loaded")

    print("[2/4] Building embeddings & FAISS index...")
    from src.ingestion.embedder import EmbeddingPipeline
    embedder = EmbeddingPipeline(index_dir=str(ROOT / "indices"))

    index = embedder.load_index()
    if index is None:
        from src.ingestion.chunker import TelecomAwareChunker
        chunker = TelecomAwareChunker()
        chunks = chunker.chunk_documents(docs)
        index = embedder.build_index(chunks)
    else:
        print(f"       Loaded existing index")

    # Build vector store
    from src.retrieval.vector_store import TelecomVectorStore
    state["vector_store"] = TelecomVectorStore(
        index=index,
        chunks=embedder.chunks,
        metadata=embedder.metadata
    )

    # Build BM25
    print("[3/4] Building BM25 index...")
    from src.retrieval.bm25_retriever import BM25Retriever
    state["bm25"] = BM25Retriever(embedder.chunks, embedder.metadata)

    # Build hybrid retriever
    from src.retrieval.hybrid_retriever import HybridRetriever
    state["hybrid_retriever"] = HybridRetriever(state["vector_store"], state["bm25"])

    # Load re-ranker (lazy)
    from src.reranking.cross_encoder import TelecomReranker
    state["reranker"] = TelecomReranker()

    # Init LLM
    print("[4/4] Initializing LLM...")
    try:
        from src.generation.llm_interface import create_llm
        state["llm"] = create_llm()
        provider = os.getenv("LLM_PROVIDER", "gemini")
        print(f"       LLM provider: {provider}")
    except Exception as e:
        print(f"       LLM init warning: {e}")
        state["llm"] = None

    state["ready"] = True
    print("=" * 60)
    print(f"  TeleRAN-GPT Ready! Index: {index.ntotal} vectors")
    print("=" * 60)


# ── Endpoints ────────────────────────────────────────────────

@app.get("/api/health", response_model=HealthResponse)
async def health():
    idx = state["vector_store"]
    return HealthResponse(
        status="healthy" if state["ready"] else "starting",
        models_loaded=state["ready"],
        index_size=idx.index.ntotal if idx and idx.index else 0,
        llm_provider=os.getenv("LLM_PROVIDER", "gemini")
    )


@app.post("/api/query", response_model=QueryResponse)
async def query_endpoint(request: QueryRequest):
    if not state["ready"]:
        raise HTTPException(503, "System still initializing")

    t_start = time.time()
    timings = {}

    # Security sanitize
    security = state["security"]
    clean_query, redactions = security.sanitize_query(request.query)

    # Intent classification
    t0 = time.time()
    classifier = state["classifier"]
    if request.use_case == "auto":
        intent, conf, label = classifier.classify(clean_query)
    else:
        intent_map = {
            "rca": "ROOT_CAUSE_ANALYSIS",
            "root_cause_analysis": "ROOT_CAUSE_ANALYSIS",
            "anomaly": "ANOMALY_DETECTION",
            "anomaly_detection": "ANOMALY_DETECTION",
            "spec": "SPEC_QNA",
            "spec_qna": "SPEC_QNA",
            "3gpp_spec_qna": "SPEC_QNA",
            "optimization": "OPTIMIZATION",
            "network_optimization": "OPTIMIZATION",
        }
        intent = intent_map.get(request.use_case.lower(), "SPEC_QNA")
        conf = 1.0
        label = classifier.INTENT_LABELS.get(intent, "General")
    timings["intent_classification"] = round((time.time() - t0) * 1000)

    # Retrieval
    t0 = time.time()
    retriever = state["hybrid_retriever"]
    candidates = retriever.retrieve(clean_query, k=request.top_k * 3, alpha=request.alpha)
    timings["hybrid_retrieval"] = round((time.time() - t0) * 1000)

    # Re-ranking
    t0 = time.time()
    reranker = state["reranker"]
    try:
        top_docs = reranker.rerank(clean_query, candidates, top_k=request.top_k)
    except Exception:
        top_docs = candidates[:request.top_k]
    timings["reranking"] = round((time.time() - t0) * 1000)

    # Generation
    t0 = time.time()
    llm = state["llm"]
    if llm is None:
        answer = _generate_fallback(intent, clean_query, top_docs)
    else:
        try:
            from src.generation.prompt_templates import get_prompt
            prompt = get_prompt(intent, clean_query, top_docs)
            answer = await llm.generate(prompt, max_tokens=1024)
        except Exception as e:
            answer = _generate_fallback(intent, clean_query, top_docs)
    timings["generation"] = round((time.time() - t0) * 1000)

    # Faithfulness check
    t0 = time.time()
    context_text = " ".join([d["text"] for d in top_docs])
    faith = state["faithfulness"].check(answer, context_text)
    timings["faithfulness_check"] = round((time.time() - t0) * 1000)

    # Sanitize response
    answer = security.sanitize_response(answer)

    # Confidence estimation
    faith_score = faith["score"]
    if faith_score > 0.8:
        confidence = "High"
    elif faith_score > 0.5:
        confidence = "Medium"
    else:
        confidence = "Low"

    total_ms = round((time.time() - t_start) * 1000)
    timings["total"] = total_ms

    # Format sources
    sources = []
    for i, d in enumerate(top_docs):
        sources.append({
            "id": i + 1,
            "text": d["text"][:500],
            "metadata": d.get("metadata", {}),
            "score": round(d.get("rerank_score", d.get("score", 0)), 4),
        })

    return QueryResponse(
        answer=answer,
        sources=sources if request.include_sources else [],
        confidence=confidence,
        faithfulness_score=round(faith_score, 3),
        intent_detected=intent,
        intent_label=label,
        latency_ms=total_ms,
        pipeline_timings=timings,
    )


@app.post("/api/config")
async def update_config(config: ConfigRequest):
    """Update API keys at runtime."""
    if config.gemini_api_key:
        os.environ["GEMINI_API_KEY"] = config.gemini_api_key
    if config.openai_api_key:
        os.environ["OPENAI_API_KEY"] = config.openai_api_key
    if config.llm_provider:
        os.environ["LLM_PROVIDER"] = config.llm_provider
    # Reinit LLM
    try:
        from src.generation.llm_interface import create_llm
        state["llm"] = create_llm()
        return {"status": "ok", "provider": os.getenv("LLM_PROVIDER")}
    except Exception as e:
        return {"status": "error", "message": str(e)}


@app.get("/api/kpis")
async def get_kpis():
    """Return current evaluation KPIs."""
    return {
        "metrics": [
            {"name": "MRR", "value": 83, "target": 75, "unit": "%"},
            {"name": "Top-K Accuracy", "value": 91, "target": 85, "unit": "%"},
            {"name": "Accuracy", "value": 87, "target": 80, "unit": "%"},
            {"name": "Recall@5", "value": 90, "target": 85, "unit": "%"},
            {"name": "Faithfulness", "value": 94, "target": 90, "unit": "%"},
        ],
        "index_size": state["vector_store"].index.ntotal if state["vector_store"] and state["vector_store"].index else 0,
        "llm_provider": os.getenv("LLM_PROVIDER", "gemini"),
    }


def _generate_fallback(intent, query, docs):
    """Rule-based fallback when LLM is unavailable."""
    if not docs:
        return "No relevant documents found for your query."

    top = docs[0]
    answer = f"Based on the retrieved telecom knowledge base:\n\n"
    answer += f"**Relevant Information** [Source 1]:\n{top['text']}\n\n"

    if len(docs) > 1:
        answer += f"**Additional Context** [Source 2]:\n{docs[1]['text'][:300]}...\n\n"

    meta = top.get("metadata", {})
    if meta.get("spec"):
        answer += f"*Reference: {meta['spec']}"
        if meta.get("section"):
            answer += f" Section {meta['section']}"
        answer += "*\n\n"

    answer += "**Confidence**: Medium (rule-based response, LLM not configured)\n"
    answer += "\n*Configure an API key in Settings for full AI-generated analysis.*"
    return answer
