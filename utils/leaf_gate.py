"""Leaf / not-leaf check that runs before disease classification."""
import torch
import torch.nn as nn
from torchvision import models

from .constants import GATE_PATH


def load_leaf_gate(device):
    """Return (backbone, weight, bias, threshold), or None if the file is absent."""
    if not GATE_PATH.is_file():
        return None
    data = torch.load(GATE_PATH, map_location=device, weights_only=True)
    backbone = models.resnet18(weights=None)
    backbone.fc = nn.Identity()
    backbone.load_state_dict(data["backbone"])
    backbone.to(device).eval()
    return backbone, data["weight"].to(device), data["bias"], data["threshold"]


def looks_like_leaf(gate, inference_transform, image, device):
    backbone, weight, bias, threshold = gate
    with torch.inference_mode():
        features = backbone(inference_transform(image).unsqueeze(0).to(device))[0]
        score = torch.sigmoid(features @ weight + bias).item()
    return score >= threshold
