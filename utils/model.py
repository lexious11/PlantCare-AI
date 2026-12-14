"""Model loading and inference utilities."""
import json

import torch
import torch.nn as nn
from torchvision import models
from torchvision.models import ResNet18_Weights

from .constants import (
    CLASS_NAMES_PATH,
    EXPECTED_NUM_CLASSES,
    MODEL_PATH,
)

DEVICE = torch.device("cpu")


def load_classifier():
    """Load the trained ResNet18 checkpoint and matching class names."""
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            "Model checkpoint was not found. Expected location: "
            f"{MODEL_PATH}. Place resnet18_augmentation_best.pth inside models/."
        )

    checkpoint = torch.load(
        MODEL_PATH,
        map_location=DEVICE,
        weights_only=True,
    )

    checkpoint_classes = checkpoint.get("class_names")

    if CLASS_NAMES_PATH.is_file():
        with CLASS_NAMES_PATH.open("r", encoding="utf-8") as file:
            class_names = json.load(file)
        if not isinstance(class_names, list) or not class_names:
            raise ValueError("class_names.json must contain a non-empty JSON list.")
        if checkpoint_classes is not None and list(checkpoint_classes) != class_names:
            raise ValueError(
                "class_names.json order does not match the checkpoint class order."
            )
    elif checkpoint_classes is not None:
        class_names = list(checkpoint_classes)
    else:
        raise FileNotFoundError(
            "Class names were not found. Add class_names.json to the project root."
        )

    if len(class_names) != EXPECTED_NUM_CLASSES:
        raise ValueError(
            f"Expected {EXPECTED_NUM_CLASSES} classes, found {len(class_names)}."
        )

    model = models.resnet18(weights=None)
    model.fc = nn.Linear(model.fc.in_features, len(class_names))
    model.load_state_dict(checkpoint["model_state_dict"])
    model.to(DEVICE)
    model.eval()

    # Same ImageNet normalization and standard ResNet18 evaluation transform.
    inference_transform = ResNet18_Weights.DEFAULT.transforms()
    return model, class_names, inference_transform
