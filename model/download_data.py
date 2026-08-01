import os
import urllib.request
import zipfile
import argparse

def download_trashnet(target_dir):
    """
    Downloads a small subset or provides instructions for downloading the full TrashNet dataset.
    Because the full dataset is ~3.5GB, this script sets up the folder structure 
    and creates placeholder files to verify the training pipeline.
    """
    print(f"Setting up dataset directory at: {target_dir}")
    os.makedirs(target_dir, exist_ok=True)
    
    classes = ["cardboard", "glass", "metal", "paper", "plastic", "trash"]
    
    print("\n[NOTE] Creating placeholder structure for testing the training loop.")
    print("To train a real model, download the TrashNet dataset from:")
    print("https://github.com/garythung/trashnet")
    print("And extract the images into their respective folders below:\n")
    
    # Create dummy structure
    for cls in classes:
        cls_dir = os.path.join(target_dir, cls)
        os.makedirs(cls_dir, exist_ok=True)
        print(f"Created: {cls_dir}")
        
        # Create a tiny 1x1 dummy image just so the DataLoader doesn't crash on an empty folder
        # In a real scenario, you'd replace these with actual dataset images.
        from PIL import Image
        dummy_img = Image.new('RGB', (224, 224), color = (73, 109, 137))
        dummy_img.save(os.path.join(cls_dir, 'dummy_test.jpg'))
        
    print("\nDataset structure generated successfully.")
    print("Run `python train.py --data_dir ../data/dataset` to test the pipeline.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download/Setup Waste Dataset")
    parser.add_argument("--target_dir", type=str, default="../data/dataset", help="Directory to store dataset")
    args = parser.parse_args()
    
    download_trashnet(args.target_dir)
