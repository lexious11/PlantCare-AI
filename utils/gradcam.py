"""Grad-CAM heatmap for the ResNet18 classifier."""
import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image
from torchvision.transforms import functional as TF


def grad_cam(model, inference_transform, image, class_index, device):
    """Return (model's view of the image, same view with a heatmap overlay)."""
    x = inference_transform(image).unsqueeze(0).to(device)
    with torch.enable_grad():
        h = model.maxpool(model.relu(model.bn1(model.conv1(x))))
        h = model.layer4(model.layer3(model.layer2(model.layer1(h))))
        logits = model.fc(torch.flatten(model.avgpool(h), 1))
        grads = torch.autograd.grad(logits[0, class_index], h)[0]

    cam = F.relu((grads.mean(dim=(2, 3), keepdim=True) * h).sum(dim=1, keepdim=True))
    cam = F.interpolate(cam, size=(224, 224), mode="bilinear", align_corners=False)[0, 0]
    cam = (cam / (cam.max() + 1e-8)).detach().cpu().numpy()

    # Same resize and centre crop as the evaluation transform.
    view = TF.center_crop(TF.resize(image, 256), 224)
    base = np.asarray(view, dtype=np.float32)
    alpha = 0.65 * cam[..., None]
    overlay = base * (1 - alpha) + np.array([255, 40, 0], dtype=np.float32) * alpha
    return view, Image.fromarray(overlay.astype(np.uint8))
