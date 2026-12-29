"""Shared application settings and paths."""
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT_DIR / "models" / "resnet18_finetune_best.pth"
GATE_PATH = ROOT_DIR / "models" / "leaf_gate.pth"
CLASS_NAMES_PATH = ROOT_DIR / "class_names.json"

MAX_IMAGES_PER_BATCH = 10
TOP_K = 5
# Below this confidence the app answers "Not sure". Starting value, not calibrated.
CONFIDENCE_THRESHOLD = 0.70
EXPECTED_NUM_CLASSES = 38
