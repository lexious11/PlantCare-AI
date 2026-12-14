"""Image loading, label formatting, and prediction functions."""
import io

import torch
from PIL import Image
from torchvision.transforms import InterpolationMode, transforms

from .constants import TOP_K


def format_class_name(label: str) -> str:
    label = label.replace("___", " — ")
    label = label.replace("__", " ")
    label = label.replace("_", " ")
    label = label.replace(",", "")
    return " ".join(label.split())


def read_uploaded_image(uploaded_file):
    """Decode an uploaded image safely and return RGB PIL image."""
    image_bytes = uploaded_file.getvalue()
    with Image.open(io.BytesIO(image_bytes)) as image:
        image.load()
        return image.convert("RGB")


def classify_image(model, class_names, inference_transform, image, device):
    """Return the top-k class predictions for one RGB image."""
    tensor = inference_transform(image.convert("RGB")).unsqueeze(0).to(device)

    with torch.inference_mode():
        logits = model(tensor)
        probabilities = torch.softmax(logits, dim=1)[0]

    count = min(TOP_K, len(class_names))
    scores, indices = torch.topk(probabilities, k=count)

    return [
        {"label": class_names[int(index)], "probability": float(score)}
        for score, index in zip(scores, indices)
    ]
