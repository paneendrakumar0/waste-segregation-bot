import torch
from torchvision import transforms
from PIL import Image
import io
from .classifier import WasteClassifier, WASTE_CLASSES
import os

# Initialize the model once when the module is imported
model = WasteClassifier(num_classes=len(WASTE_CLASSES))

# Load dummy or actual weights here (for now, we'll just leave it uninitialized for structural purposes)
# if os.path.exists('weights.pth'):
#     model.load_state_dict(torch.load('weights.pth'))
model.eval()

# Preprocessing transforms (standard for ResNet on ImageNet)
preprocess = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

def predict_image(image_bytes: bytes) -> str:
    """
    Takes image bytes, runs inference using the WasteClassifier,
    and returns the predicted waste category as a string.
    """
    try:
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        input_tensor = preprocess(image)
        input_batch = input_tensor.unsqueeze(0) # create a mini-batch as expected by the model

        with torch.no_grad():
            output = model(input_batch)
        
        # Get the predicted class index
        _, predicted_idx = torch.max(output, 1)
        predicted_class = WASTE_CLASSES[predicted_idx.item()]
        
        return predicted_class
    except Exception as e:
        print(f"Error during inference: {e}")
        return "unknown"
