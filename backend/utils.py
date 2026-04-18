import numpy as np
import torch
from PIL import Image
import albumentations as A
from albumentations.pytorch import ToTensorV2

# =========================
# Transform (Matching Kaggle inference setup)
# =========================
infer_transform = A.Compose([
    A.Resize(224, 224),
    A.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    ),
    ToTensorV2(),
])

# =========================
# Preprocess image
# =========================
def preprocess_image(image: Image.Image):
    """
    Accepts a PIL Image object (already opened and converted to RGB).
    Applies the same transform used in Kaggle inference.
    """
    try:
        img_np = np.array(image)  # image is already PIL RGB, convert to numpy

        tensor = infer_transform(image=img_np)['image']
        tensor = tensor.unsqueeze(0)  # Add batch dim: [1, 3, 224, 224]
        return tensor

    except Exception as e:
        raise ValueError(f"Image processing failed: {str(e)}")

# =========================
# Prediction logic
# =========================
def predict_image(model, tensor, device, image=None):
    tensor = tensor.to(device)

    with torch.no_grad():
        output = model(tensor)
        # Handle case where output might be [1, 1] tensor
        if output.dim() > 0:
            output = output.squeeze()
        prob = torch.sigmoid(output).item()
        
        print(f"[DEBUG] Raw output: {output}")
        print(f"[DEBUG] Output shape: {output.shape if hasattr(output, 'shape') else 'scalar'}")
        print(f"[DEBUG] Probability (after sigmoid): {prob}")

    label = "FAKE" if prob > 0.5 else "REAL"
    confidence = prob if prob > 0.5 else (1 - prob)

    result = {
        "label": label,
        "confidence": round(confidence * 100, 2),
        "raw_probability": round(prob, 4)
    }

    # Add image info if available
    if image is not None:
        result["image_info"] = {
            "size": image.size,
            "format": image.format or "Unknown",
            "mode": image.mode
        }

    return result