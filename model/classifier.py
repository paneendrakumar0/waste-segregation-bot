import torch
import torch.nn as nn
from torchvision import models

class WasteClassifier(nn.Module):
    def __init__(self, num_classes=6):
        super(WasteClassifier, self).__init__()
        # Load a pre-trained ResNet50 model
        self.backbone = models.resnet50(weights='IMAGENET1K_V1')
        # Replace the final fully connected layer to match our num_classes
        num_ftrs = self.backbone.fc.in_features
        self.backbone.fc = nn.Linear(num_ftrs, num_classes)

    def forward(self, x):
        return self.backbone(x)

# Categories based on standard waste segregation models (e.g. TrashNet)
WASTE_CLASSES = [
    "cardboard",
    "glass",
    "hazardous",
    "metal",
    "organic",
    "paper",
    "plastic",
    "textile",
    "trash"
]
