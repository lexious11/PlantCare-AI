"""Shared application settings and paths."""
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT_DIR / "models" / "resnet18_augmentation_best.pth"
CLASS_NAMES_PATH = ROOT_DIR / "class_names.json"

MAX_IMAGES_PER_BATCH = 10
TOP_K = 5
EXPECTED_NUM_CLASSES = 38
