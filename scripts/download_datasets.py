"""
Dataset downloader and integrator for TeleRAN-GPT.
Downloads TeleQnA from GitHub and Tele-Data/Tele-Eval from HuggingFace.

Sources:
  - TeleQnA: https://github.com/netop-team/TeleQnA (10,000 MCQ, password-protected zip)
  - Tele-Data: https://huggingface.co/datasets/AliMaatouk/Tele-Data (3GPP, arXiv, Wikipedia)
  - Tele-Eval: https://huggingface.co/datasets/AliMaatouk/Tele-Eval (750K QnA pairs)
  - Tele-LLMs: https://github.com/Ali-maatouk/Tele-LLMs (specialized telecom LLMs)
"""
import os
import sys
import json
import zipfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent.parent
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"


def download_teleqna():
    """Download and extract TeleQnA dataset from GitHub."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    zip_url = "https://raw.githubusercontent.com/netop-team/TeleQnA/main/TeleQnA.zip"
    zip_path = RAW_DIR / "TeleQnA.zip"
    extract_dir = RAW_DIR / "TeleQnA"

    if extract_dir.exists() and any(extract_dir.iterdir()):
        print("[TeleQnA] Already downloaded and extracted.")
        return extract_dir

    print(f"[TeleQnA] Downloading from {zip_url}...")
    try:
        urllib.request.urlretrieve(zip_url, str(zip_path))
        print(f"[TeleQnA] Downloaded {zip_path.stat().st_size / 1024:.0f} KB")
    except Exception as e:
        print(f"[TeleQnA] Download failed: {e}")
        return None

    # Extract with password
    print("[TeleQnA] Extracting (password: teleqnadataset)...")
    extract_dir.mkdir(exist_ok=True)
    try:
        with zipfile.ZipFile(str(zip_path), 'r') as zf:
            zf.extractall(str(extract_dir), pwd=b"teleqnadataset")
        print(f"[TeleQnA] Extracted to {extract_dir}")
    except Exception as e:
        print(f"[TeleQnA] Extraction failed: {e}")
        print("[TeleQnA] The zip may require a newer zipfile module or pyzipper.")
        print("[TeleQnA] Install: pip install pyzipper")
        try:
            import pyzipper
            with pyzipper.AESZipFile(str(zip_path), 'r') as zf:
                zf.extractall(str(extract_dir), pwd=b"teleqnadataset")
            print(f"[TeleQnA] Extracted with pyzipper to {extract_dir}")
        except ImportError:
            print("[TeleQnA] pyzipper not installed. Using embedded samples instead.")
            return None
        except Exception as e2:
            print(f"[TeleQnA] pyzipper extraction also failed: {e2}")
            return None

    return extract_dir


def load_teleqna_from_file(teleqna_dir):
    """Load TeleQnA questions from extracted JSON files."""
    questions = []
    if teleqna_dir is None:
        return questions

    # Look for JSON/txt files
    for f in teleqna_dir.rglob("*"):
        if f.suffix in ('.json', '.txt') and f.stat().st_size > 100:
            try:
                with open(f, 'r', encoding='utf-8') as fh:
                    data = json.load(fh)
                if isinstance(data, dict):
                    for qid, qdata in data.items():
                        if isinstance(qdata, dict) and "question" in qdata:
                            questions.append(qdata)
                elif isinstance(data, list):
                    questions.extend(data)
                print(f"[TeleQnA] Loaded {len(questions)} questions from {f.name}")
            except Exception as e:
                print(f"[TeleQnA] Could not parse {f.name}: {e}")

    return questions


def teleqna_to_kb_docs(questions):
    """Convert TeleQnA MCQ questions to knowledge base documents."""
    docs = []
    for q in questions:
        question = q.get("question", "")
        answer = q.get("answer", "")
        explanation = q.get("explanation", "")
        category = q.get("category", "General")

        # Build options text
        options = []
        for key in sorted(q.keys()):
            if key.startswith("option"):
                options.append(f"{key}: {q[key]}")
        options_text = "\n".join(options)

        # Create KB doc from question + answer + explanation
        text = f"TeleQnA Question: {question}\n"
        if options_text:
            text += f"Options:\n{options_text}\n"
        text += f"Correct Answer: {answer}\n"
        if explanation:
            text += f"Explanation: {explanation}"

        docs.append({
            "text": text.strip(),
            "metadata": {
                "source_type": "TeleQnA",
                "category": category,
                "spec": "TeleQnA Benchmark",
            }
        })

    return docs


def download_tele_eval_sample():
    """Download a sample of Tele-Eval from HuggingFace (if datasets lib available)."""
    try:
        from datasets import load_dataset
        print("[Tele-Eval] Downloading from HuggingFace...")
        dataset = load_dataset("AliMaatouk/Tele-Eval", split="data", streaming=True, trust_remote_code=True)

        docs = []
        for i, sample in enumerate(dataset):
            if i >= 500:  # Take first 500 for KB
                break
            statement = sample.get("Statement", "")
            answer = sample.get("Answer", "")
            if statement and answer:
                docs.append({
                    "text": f"Q: {statement}\nA: {answer}",
                    "metadata": {
                        "source_type": "Tele-Eval",
                        "spec": "Tele-Eval HuggingFace",
                        "category": "Telecom QnA",
                    }
                })
        print(f"[Tele-Eval] Loaded {len(docs)} QnA pairs")
        return docs
    except ImportError:
        print("[Tele-Eval] 'datasets' library not installed. Skipping.")
        print("[Tele-Eval] Install with: pip install datasets")
        return []
    except Exception as e:
        print(f"[Tele-Eval] Error: {e}")
        return []


def download_tele_data_sample():
    """Download a sample of Tele-Data from HuggingFace (3GPP standards corpus)."""
    try:
        import urllib.request
        print("[Tele-Data] Downloading 3GPP standards directly from HuggingFace...")
        url = "https://huggingface.co/datasets/AliMaatouk/Tele-Data/resolve/main/standard/standard.jsonl"
        req = urllib.request.Request(url)
        
        docs = []
        with urllib.request.urlopen(req) as response:
            for _ in range(300):
                line = response.readline()
                if not line:
                    break
                sample = json.loads(line.decode('utf-8'))
                
                content = sample.get("content", "")
                category = sample.get("category", "General")
                meta_raw = sample.get("metadata", "{}")

                if isinstance(meta_raw, str):
                    try:
                        meta = json.loads(meta_raw)
                    except:
                        meta = {}
                else:
                    meta = meta_raw if isinstance(meta_raw, dict) else {}

                if content and len(content) > 50:
                    text = content[:2000] if len(content) > 2000 else content
                    docs.append({
                        "text": text,
                        "metadata": {
                            "source_type": f"Tele-Data_{category}",
                            "spec": meta.get("title", category),
                            "category": category,
                        }
                    })
        print(f"[Tele-Data] Loaded {len(docs)} documents")
        return docs
    except Exception as e:
        print(f"[Tele-Data] Error: {e}")
        return []


def save_processed_kb(docs, filename="external_kb.json"):
    """Save processed KB docs for fast loading."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    out_path = PROCESSED_DIR / filename
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(docs, f, ensure_ascii=False, indent=2)
    print(f"[KB] Saved {len(docs)} docs to {out_path}")
    return out_path


def load_processed_kb(filename="external_kb.json"):
    """Load previously processed KB."""
    path = PROCESSED_DIR / filename
    if path.exists():
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


def run_full_download():
    """Download all datasets and build the external KB."""
    print("=" * 60)
    print("  TeleRAN-GPT Dataset Downloader")
    print("=" * 60)
    print()

    all_docs = []

    # 1. TeleQnA
    print("--- Step 1: TeleQnA (GitHub) ---")
    teleqna_dir = download_teleqna()
    if teleqna_dir:
        questions = load_teleqna_from_file(teleqna_dir)
        kb_docs = teleqna_to_kb_docs(questions)
        all_docs.extend(kb_docs)
        print(f"    -> {len(kb_docs)} KB docs from TeleQnA")
    else:
        print("    -> Using embedded TeleQnA samples instead")
    print()

    # 2. Tele-Eval
    print("--- Step 2: Tele-Eval (HuggingFace) ---")
    tele_eval_docs = download_tele_eval_sample()
    all_docs.extend(tele_eval_docs)
    print(f"    -> {len(tele_eval_docs)} KB docs from Tele-Eval")
    print()

    # 3. Tele-Data (3GPP corpus)
    print("--- Step 3: Tele-Data (HuggingFace) ---")
    tele_data_docs = download_tele_data_sample()
    all_docs.extend(tele_data_docs)
    print(f"    -> {len(tele_data_docs)} KB docs from Tele-Data")
    print()

    # Save
    if all_docs:
        save_processed_kb(all_docs)

    print()
    print("=" * 60)
    print(f"  Total external KB: {len(all_docs)} documents")
    print(f"  Sources: TeleQnA, Tele-Eval, Tele-Data (3GPP/O-RAN)")
    print(f"  References:")
    print(f"    - https://github.com/netop-team/TeleQnA")
    print(f"    - https://github.com/Ali-maatouk/Tele-LLMs")
    print(f"    - https://huggingface.co/AliMaatouk/Tele-Data")
    print(f"    - https://huggingface.co/AliMaatouk/Tele-Eval")
    print("=" * 60)

    return all_docs


if __name__ == "__main__":
    run_full_download()
