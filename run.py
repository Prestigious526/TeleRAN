"""
TeleRAN-GPT Launcher
Starts both the FastAPI backend and serves the UI.
"""
import os
import sys
import subprocess
import time
import webbrowser
from pathlib import Path

ROOT = Path(__file__).parent

def main():
    print()
    print("=" * 60)
    print("  TeleRAN-GPT | RAG-Based Telecom RAN Assistant")
    print("=" * 60)
    print()

    # Check .env
    env_file = ROOT / ".env"
    if not env_file.exists():
        example = ROOT / ".env.example"
        if example.exists():
            import shutil
            shutil.copy(example, env_file)
            print("[INFO] Created .env from .env.example")
            print("[INFO] Edit .env to add your API key for LLM generation")
            print()

    # Create indices dir
    (ROOT / "indices").mkdir(exist_ok=True)

    api_port = int(os.getenv("API_PORT", "8000"))
    ui_port = int(os.getenv("UI_PORT", "8080"))

    print(f"  API Server:  http://localhost:{api_port}")
    print(f"  Web UI:      http://localhost:{ui_port}")
    print()
    print("  Starting servers...")
    print()

    # Start API server
    api_proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "api.main:app",
         "--host", "0.0.0.0", "--port", str(api_port)],
        cwd=str(ROOT)
    )

    # Start simple HTTP server for UI
    ui_proc = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(ui_port),
         "--directory", str(ROOT / "ui")],
        cwd=str(ROOT)
    )

    # Open browser after a short delay
    time.sleep(3)
    webbrowser.open(f"http://localhost:{ui_port}")

    try:
        api_proc.wait()
    except KeyboardInterrupt:
        print("\nShutting down...")
        api_proc.terminate()
        ui_proc.terminate()


if __name__ == "__main__":
    main()
