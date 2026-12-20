import sys
from pathlib import Path

# Allow running pytest without an editable install.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
