from pathlib import Path
import sys
import importlib.util

ROOT_DIR = Path(__file__).resolve().parent
BACKEND_DIR = ROOT_DIR / "back-end"
BACKEND_MAIN = BACKEND_DIR / "main.py"

sys.path.insert(0, str(BACKEND_DIR))

spec = importlib.util.spec_from_file_location("backend_main", BACKEND_MAIN)
backend_main = importlib.util.module_from_spec(spec)
if spec.loader is None:
    raise ImportError(f"Could not load backend main from {BACKEND_MAIN}")
spec.loader.exec_module(backend_main)

app = backend_main.app
