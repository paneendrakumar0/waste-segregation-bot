import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, random_split
import os
import argparse
from torch.utils.data import Dataset
from classifier import WasteClassifier, WASTE_CLASSES
from dataset import WasteDataset, get_train_transforms, get_val_transforms

class TransformWrapper(Dataset):
    def __init__(self, subset, transform=None):
        self.subset = subset
        self.transform = transform
        
    def __getitem__(self, index):
        image, label = self.subset[index]
        if self.transform:
            image = self.transform(image)
        return image, label
        
    def __len__(self):
        return len(self.subset)

def train_model(data_dir, epochs=30, batch_size=32, lr=0.001, save_path="weights.pth"):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Training on device: {device}")

    # Load full dataset without transforms
    full_dataset = WasteDataset(root_dir=data_dir, transform=None)
    
    if len(full_dataset) == 0:
        print(f"Error: No images found in {data_dir}. Please ensure the directory contains subfolders of images.")
        return

    # Split into train and validation (80% / 20%)
    train_size = int(0.8 * len(full_dataset))
    val_size = len(full_dataset) - train_size
    train_subset, val_subset = random_split(full_dataset, [train_size, val_size])
    
    # Apply proper transforms using the wrapper
    train_dataset = TransformWrapper(train_subset, transform=get_train_transforms())
    val_dataset = TransformWrapper(val_subset, transform=get_val_transforms())

    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True, num_workers=0)
    val_loader = DataLoader(val_dataset, batch_size=batch_size, shuffle=False, num_workers=0)

    # Initialize model
    model = WasteClassifier(num_classes=len(full_dataset.classes))
    model = model.to(device)

    # Loss and optimizer with label smoothing and AdamW for better generalization
    criterion = nn.CrossEntropyLoss(label_smoothing=0.1)
    optimizer = optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)

    # Training Loop
    best_acc = 0.0
    for epoch in range(epochs):
        model.train()
        running_loss = 0.0
        
        for inputs, labels in train_loader:
            inputs, labels = inputs.to(device), labels.to(device)
            
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            
            running_loss += loss.item() * inputs.size(0)
            
        epoch_loss = running_loss / len(train_dataset)
        
        # Validation
        model.eval()
        correct = 0
        total = 0
        with torch.no_grad():
            for inputs, labels in val_loader:
                inputs, labels = inputs.to(device), labels.to(device)
                outputs = model(inputs)
                _, predicted = torch.max(outputs.data, 1)
                total += labels.size(0)
                correct += (predicted == labels).sum().item()
                
        val_acc = 100 * correct / total
        print(f"Epoch {epoch+1}/{epochs} - Loss: {epoch_loss:.4f} - Val Accuracy: {val_acc:.2f}%")
        
        # Save best model
        if val_acc > best_acc:
            best_acc = val_acc
            torch.save(model.state_dict(), save_path)
            print(f"Saved new best model to {save_path}")
            
        scheduler.step()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train Waste Segregation Model")
    parser.add_argument("--data_dir", type=str, default="../data/dataset", help="Path to dataset directory")
    parser.add_argument("--epochs", type=int, default=30, help="Number of training epochs")
    parser.add_argument("--batch_size", type=int, default=32, help="Batch size")
    parser.add_argument("--lr", type=float, default=0.001, help="Learning rate")
    parser.add_argument("--save_path", type=str, default="model_weights.pth", help="Path to save the best model weights")
    
    args = parser.parse_args()
    
    train_model(args.data_dir, args.epochs, args.batch_size, args.lr, args.save_path)
