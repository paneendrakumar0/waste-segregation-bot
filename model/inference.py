import torch
from torchvision import transforms
from PIL import Image
import io
from .classifier import WasteClassifier, WASTE_CLASSES
import os

# Initialize the model once when the module is imported
model = WasteClassifier(num_classes=len(WASTE_CLASSES))

# Load actual weights
weights_path = os.path.join(os.path.dirname(__file__), 'model_weights.pth')
if os.path.exists(weights_path):
    model.load_state_dict(torch.load(weights_path, map_location=torch.device('cpu')))
    print(f"Loaded model weights from {weights_path}")
else:
    print(f"Warning: No model weights found at {weights_path}")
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
        image = Image.open(io.BytesIO(image_bytes))
        
        # Handle transparent PNGs by pasting over a white background
        if image.mode in ('RGBA', 'LA') or (image.mode == 'P' and 'transparency' in image.info):
            image = image.convert('RGBA')
            background = Image.new('RGBA', image.size, (255, 255, 255, 255))
            background.paste(image, mask=image)
            image = background.convert('RGB')
        else:
            image = image.convert('RGB')
            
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
