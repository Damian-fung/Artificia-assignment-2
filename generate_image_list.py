#!/usr/bin/env python3
"""
Generate image list from classified directory for the stats dashboard
"""
import os
import json
from pathlib import Path

def generate_image_list(scan_dir):
    """Scan classified/dataset directory and generate image list"""
    classified_dir = Path(scan_dir)
    images = []
    
    if not classified_dir.exists():
        print(f"Warning: {classified_dir} not found")
        return images
    
    # Scan all subdirectories (dog, other, etc.)
    for subdir in sorted(classified_dir.iterdir()):
        if subdir.is_dir():
            category = subdir.name
            
            # Get all jpg and png files in this category
            for file_path in sorted(subdir.glob('*.jpg')) + sorted(subdir.glob('*.png')):
                filename = file_path.name
                # Extract breed from filename (everything before first underscore)
                breed = filename.split('_')[0] if '_' in filename else 'Unknown'
                
                images.append({
                    'breed': breed,
                    'category': category,
                    'filename': filename,
                    'path': f'{scan_dir}/{category}/{filename}'
                })
    
    return images

def main():
    images = []
    for image in generate_image_list('classified'):
        images.append(image)
    for image in generate_image_list('dataset'):
        images.append(image)
    
    # Save as JSON for use in stats.html
    output_file = 'image_list.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(images, f, ensure_ascii=False, indent=2)
    
    # Print statistics
    print(f"Generated image list: {len(images)} images found")
    
    # Count by breed and category
    breed_counts = {}
    category_counts = {}
    
    for img in images:
        breed = img['breed']
        category = img['category']
        breed_counts[breed] = breed_counts.get(breed, 0) + 1
        category_counts[category] = category_counts.get(category, 0) + 1
    
    print("\nBreed statistics:")
    for breed, count in sorted(breed_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"  {breed}: {count}")
    
    print("\nCategory statistics:")
    for category, count in sorted(category_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"  {category}: {count}")
    
    print(f"\nImage list saved to: {output_file}")

if __name__ == '__main__':
    main()
