import os
import shutil
import uuid
import argparse

MAPPING = {
    # archive (1) unified
    "battery": "hazardous",
    "glass": "glass",
    "metal": "metal",
    "organic_waste": "organic",
    "paper_cardboard": "paper",
    "plastic": "plastic",
    "textiles": "textile",
    "trash": "trash",
    # archive (1) Hazardous
    "batteries": "hazardous",
    "e-waste": "hazardous",
    "paints": "hazardous",
    "pesticides": "hazardous",
    # archive (1) Non-Recyclable
    "ceramic_product": "trash",
    "diapers": "trash",
    "platics_bags_wrappers": "plastic",
    "sanitary_napkin": "trash",
    "stroform_product": "trash",
    # archive (1) Organic
    "coffee_tea_bags": "organic",
    "egg_shells": "organic",
    "food_scraps": "organic",
    "kitchen_waste": "organic",
    "yard_trimmings": "organic",
    # archive (1) Recyclable
    "cans_all_type": "metal",
    "glass_containers": "glass",
    "paper_products": "paper",
    "plastic_bottles": "plastic",
    # dataset
    "cardboard": "cardboard",
    "paper": "paper",
    # realwaste
    "Cardboard": "cardboard",
    "Food Organics": "organic",
    "Glass": "glass",
    "Metal": "metal",
    "Miscellaneous Trash": "trash",
    "Paper": "paper",
    "Plastic": "plastic",
    "Textile Trash": "textile",
    "Vegetation": "organic"
}

def ingest_data(source_root, target_root, max_per_class):
    print(f"Starting ingestion from {source_root} to {target_root}")
    print(f"Max images per class limit: {max_per_class}")
    
    os.makedirs(target_root, exist_ok=True)
    
    # Initialize target class folders and counters
    class_counts = {v: 0 for v in set(MAPPING.values())}
    for cls in class_counts.keys():
        os.makedirs(os.path.join(target_root, cls), exist_ok=True)
        
    for root, dirs, files in os.walk(source_root):
        folder_name = os.path.basename(root)
        if folder_name in MAPPING:
            target_class = MAPPING[folder_name]
            
            # Skip if we already hit the max for this class
            if class_counts[target_class] >= max_per_class:
                continue
                
            image_files = [f for f in files if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
            
            for f in image_files:
                if class_counts[target_class] >= max_per_class:
                    break
                    
                src_path = os.path.join(root, f)
                ext = os.path.splitext(f)[1]
                new_name = f"{uuid.uuid4().hex}{ext}"
                dst_path = os.path.join(target_root, target_class, new_name)
                
                try:
                    shutil.copy2(src_path, dst_path)
                    class_counts[target_class] += 1
                except Exception as e:
                    print(f"Error copying {src_path}: {e}")
                    
    print("\nIngestion Complete! Final Counts:")
    for cls, count in sorted(class_counts.items()):
        print(f"  {cls}: {count}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Ingest and standardize waste datasets")
    parser.add_argument("--source_dir", type=str, default=r"F:\moved\CCARnD\2025\Aarohan2026\Smart Bin\Arduino", help="Root directory of raw datasets")
    parser.add_argument("--target_dir", type=str, default=r"..\data\dataset", help="Directory to store standardized dataset")
    parser.add_argument("--max_per_class", type=int, default=2000, help="Maximum number of images per class to copy")
    
    args = parser.parse_args()
    
    ingest_data(args.source_dir, args.target_dir, args.max_per_class)
