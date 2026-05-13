# TeleRAN-GPT: Hackathon Submission Details

## 1. Problem Understanding and Selection Rationale
**Problem Description:** Telecom Radio Access Networks (RANs) have reached unprecedented levels of complexity, particularly with the advent of 5G, 3GPP Release 16/18, and O-RAN architectures. Network operators face massive volumes of logs, alarms, and intricate technical specifications. Traditional network management relies heavily on manual intervention by Subject Matter Experts (SMEs), leading to slow Root Cause Analysis (RCA), delayed anomaly detection, and scalability bottlenecks.

**Why We Selected It:** The gap between the rapid evolution of telecom standards and the human capacity to troubleshoot them is widening. A specialized, domain-aware Generative AI solution is the perfect bridge. We chose this problem because solving it delivers immediate, quantifiable value: reducing Mean Time to Repair (MTTR), minimizing network downtime, and democratizing complex 3GPP knowledge for junior engineers, all while navigating strict data privacy constraints.

## 2. Solution and Approach
**Our Solution (TeleRAN-GPT):** We built a highly specialized Retrieval-Augmented Generation (RAG) assistant tailored specifically for Telecom RAN operations. 

**Approach Details:**
* **Telecom-Aware Ingestion:** Standard text chunkers break telecom specifications abruptly. We implemented a `TelecomAwareChunker` that preserves 3GPP table structures, parameter definitions, and hierarchical sections.
* **Hybrid Retrieval Pipeline:** Telecom jargon often fails with dense embeddings alone. We utilize a dual-pipeline: dense vector retrieval (FAISS with `all-MiniLM-L6-v2`) to capture semantic meaning, and sparse retrieval (BM25) to capture exact keyword matches (e.g., "TS 38.331", "RRC_INACTIVE"). Results are fused using Reciprocal Rank Fusion (RRF).
* **Intent-Based Routing:** Queries are classified into specific intents (RCA, Anomaly Detection, Spec QnA, Optimization) to route them to the most relevant knowledge subsets and adapt the LLM prompt context dynamically.
* **Security & Hallucination Mitigation:** We integrated a `TelecomSecurityLayer` to redact sensitive PII (IMSIs, IP addresses, tokens) before processing. Responses are verified against retrieved contexts using an NLI-based (Natural Language Inference) Faithfulness Checker (`deberta-v3-small`) to ensure zero hallucinations.

## 3. Data Flow Diagram & Technical Architecture

### Architecture Code (Mermaid)

```mermaid
graph TD
    %% User Interaction
    User[Network Engineer] -->|Query| UI[TeleRAN-GPT Frontend]
    UI -->|API Request| API[FastAPI Backend]

    %% Pre-processing & Security
    API --> Intent[Telecom Intent Classifier]
    API --> SecIn[Security Layer: PII Redaction]
    
    %% Hybrid Retrieval
    SecIn --> Router{Query Router}
    Router -->|Query| Dense[FAISS Dense Retrieval]
    Router -->|Query| Sparse[BM25 Sparse Retrieval]
    
    %% Knowledge Base
    KB[(Telecom Knowledge Base\nTeleQnA / 3GPP / O-RAN)] --> Dense
    KB --> Sparse
    
    %% Fusion & Re-ranking
    Dense --> RRF[Reciprocal Rank Fusion]
    Sparse --> RRF
    RRF --> ReRank[Cross-Encoder Re-ranker]
    
    %% Generation & Verification
    ReRank --> LLM[LLM Generator]
    LLM --> Faith[NLI Faithfulness Checker]
    
    %% Post-processing
    Faith --> SecOut[Security Layer: PII Restoration]
    SecOut --> UI
    
    %% Styling
    classDef secure fill:#f9d0c4,stroke:#333,stroke-width:2px;
    classDef retrieve fill:#d4e6f1,stroke:#333,stroke-width:2px;
    classDef ai fill:#d5f5e3,stroke:#333,stroke-width:2px;
    
    class SecIn,SecOut secure;
    class Dense,Sparse,RRF,KB retrieve;
    class LLM,ReRank,Faith,Intent ai;
```

**Technical Plausibility & Constraints:**
* **Plausibility:** The architecture is built on proven, open-source technologies (FastAPI, SentenceTransformers, FAISS) and is designed to run entirely locally or on private clouds to maintain strict network security.
* **Constraints:** 
  * **Memory/Compute:** Cross-encoder re-ranking and NLI-based faithfulness checking add latency (~1-2 seconds) and require GPU acceleration for real-time production scale.
  * **Context Windows:** Complex RCA spanning multiple network logs requires careful context window management to avoid exceeding token limits.

## 4. Uniqueness vs. State of the Art (SoTA)
**State of the Art:** Current generic enterprise RAG systems (e.g., standard LangChain + OpenAI) fail in telecom because they hallucinate technical parameters, cannot handle exact specification references, and lack compliance with network privacy laws.

**Our Novelty & Unique Value Proposition (UVP):**
* **Telecom-Specific RRF:** Fusing semantic search with BM25 specifically tuned for 3GPP acronyms.
* **Embedded Faithfulness Scoring:** Unlike generic wrappers, our system actively scores its own response against the retrieved specs using a cross-encoder NLI model, refusing to answer if the hallucination risk is high.
* **Zero-Leakage Guarantee:** The integrated Regex and Entropy-based security layer redacts network topology data (IPs, Bearers, IMSIs) *before* the query ever hits the retrieval or generation pipeline.

**Pain Points Addressed:** Reduces SME fatigue, guarantees data privacy, and enforces 100% adherence to telecom standards over LLM assumptions.

## 5. Open Datasets
* **TeleQnA:** 10,000+ multiple-choice questions from 3GPP standard documents to build the core domain knowledge.
* **Tele-Data / Tele-Eval:** Comprehensive datasets containing 3GPP releases, telecom arXiv papers, and Wikipedia knowledge.
* **O-RAN / Simu5G Samples:** Subsets of network logs and KPIs to simulate anomaly detection and Root Cause Analysis scenarios.

## 6. Open Models
* **Embeddings:** `all-MiniLM-L6-v2` (Fast, optimized for dense retrieval).
* **Re-ranking:** `cross-encoder/ms-marco-MiniLM-L-6-v2` (Improves precision of top-K telecom documents).
* **Faithfulness (NLI):** `cross-encoder/nli-deberta-v3-small` (Used to verify premise vs. hypothesis for hallucination checking).
* **Generation (LLM):** Agnostic backend designed to plug into specialized open models like `Llama-3-8B-Tele` or API providers (Gemini/OpenAI) depending on deployment constraints.

## 7. Key Processes, Best Practices & Creative AI Use
* **Process / Best Practices:**
  * **Test-Driven RAG:** We implemented an automated evaluation framework (`benchmark_runner.py`) that continuously evaluates the pipeline against the TeleQnA dataset for MRR (Mean Reciprocal Rank), Hit Rate, and Faithfulness.
  * **Progressive Degradation:** If the Faithfulness score drops below a safe threshold (e.g., 0.6), the system automatically gracefully degrades, informing the engineer that it lacks confident specification backing rather than guessing.
* **Creative Use of AI Tools:**
  * Used AI pair-programming to rapidly iterate on complex regex constraints for the Security Layer.
  * Leveraged LLMs during the build process to synthetically map 3GPP document structures into optimized python chunking logic, significantly reducing manual data parsing time.
