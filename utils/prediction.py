"""Image loading, label formatting, and prediction functions."""
import io

import torch
from PIL import Image, ImageOps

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
        # Phone photos store rotation in EXIF metadata.
        return ImageOps.exif_transpose(image).convert("RGB")


def classify_image(model, class_names, inference_transform, image, device, plant=None):
    """Return the top-k class predictions for one RGB image.

    With `plant` set, only that plant's classes are ranked. Probabilities are
    not rescaled, so a photo that looks like another plant stays "not sure".
    """
    tensor = inference_transform(image.convert("RGB")).unsqueeze(0).to(device)

    with torch.inference_mode():
        logits = model(tensor)
        probabilities = torch.softmax(logits, dim=1)[0]

    allowed = [
        i for i, name in enumerate(class_names)
        if plant is None or name.split("___")[0] == plant
    ]
    count = min(TOP_K, len(allowed))
    scores, order = torch.topk(probabilities[allowed], k=count)
    indices = [allowed[int(i)] for i in order]

    return [
        {"label": class_names[int(index)], "probability": float(score)}
        for score, index in zip(scores, indices)
    ]
