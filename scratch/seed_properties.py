import sqlite3
import os
import shutil

# Paths
db_path = r'e:\Real state managment\instance\real_estate.db'
source_image_dir = r'e:\Real state managment\Image\Home'
dest_image_dir = r'e:\Real state managment\app\static\images'

# Ensure destination exists
os.makedirs(dest_image_dir, exist_ok=True)

# List of images to add and their details
# Based on: Home 05 (Villa).jpg, Home 06 (House).jpg, Home 07 (House).jpg, 
# Home 08 (Resort).jpg, Home 08 (Villa).jpg, Home09 (House).jpg, 
# Home 10 (Flat).jpg, Home 11 (Flat).jpg, Home 12 (Resort).jpg

new_properties = [
    {
        'title': 'Grand Emerald Villa',
        'location': 'Goa, India',
        'price': 'Rs.2,50,00,000',
        'land_size': '60x90sq',
        'bedrooms': 5,
        'feature': 'Private Pool & Garden',
        'image': 'Home 05 (Villa).jpg',
        'type': 'Villa'
    },
    {
        'title': 'Serene Suburban House',
        'location': 'Bangalore, India',
        'price': 'Rs.1,20,00,000',
        'land_size': '30x40sq',
        'bedrooms': 3,
        'feature': 'Backyard Garden',
        'image': 'Home 06 (House).jpg',
        'type': 'House'
    },
    {
        'title': 'Skyline Modern House',
        'location': 'Pune, India',
        'price': 'Rs.1,80,00,000',
        'land_size': '40x60sq',
        'bedrooms': 4,
        'feature': 'Modern Architecture',
        'image': 'Home 07 (House).jpg',
        'type': 'House'
    },
    {
        'title': 'Azure Bay Resort',
        'location': 'Kerala, India',
        'price': 'Rs.4,50,00,000',
        'land_size': '100x150sq',
        'bedrooms': 8,
        'feature': 'Beachfront View',
        'image': 'Home 08 (Resort).jpg',
        'type': 'Resort'
    },
    {
        'title': 'Royal Palm Villa',
        'location': 'Mysore, India',
        'price': 'Rs.2,10,00,000',
        'land_size': '50x80sq',
        'bedrooms': 4,
        'feature': 'Luxury Interiors',
        'image': 'Home 08 (Villa).jpg',
        'type': 'Villa'
    },
    {
        'title': 'Contemporary Dwelling',
        'location': 'Hyderabad, India',
        'price': 'Rs.1,65,00,000',
        'land_size': '35x55sq',
        'bedrooms': 3,
        'feature': 'Smart Home Tech',
        'image': 'Home09 (House).jpg',
        'type': 'House'
    },
    {
        'title': 'Urban Heights Flat',
        'location': 'Mumbai, India',
        'price': 'Rs.95,00,000',
        'land_size': '1200sq ft',
        'bedrooms': 2,
        'feature': 'City View',
        'image': 'Home 10 (Flat).jpg',
        'type': 'Flat'
    },
    {
        'title': 'Silver Oak Apartment',
        'location': 'Chennai, India',
        'price': 'Rs.75,00,000',
        'land_size': '1000sq ft',
        'bedrooms': 2,
        'feature': 'Gym Access',
        'image': 'Home 11 (Flat).jpg',
        'type': 'Flat'
    },
    {
        'title': 'Mountain Retreat Resort',
        'location': 'Manali, India',
        'price': 'Rs.3,80,00,000',
        'land_size': '80x120sq',
        'bedrooms': 6,
        'feature': 'Hilly Terrain',
        'image': 'Home 12 (Resort).jpg',
        'type': 'Resort'
    }
]

def update_db():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    for prop in new_properties:
        # Copy image
        src = os.path.join(source_image_dir, prop['image'])
        
        # Sanitize filename for static URL (replace spaces with underscores)
        sanitized_name = prop['image'].replace(' ', '_')
        dst = os.path.join(dest_image_dir, sanitized_name)
        
        if os.path.exists(src):
            shutil.copy2(src, dst)
            print(f"Copied: {prop['image']} -> {sanitized_name}")
        else:
            print(f"Warning: Image not found: {src}")
            # Try matching even if naming is slightly off (like missing space)
            # Home09 (House).jpg case
            pass

        # Insert into DB
        # title, location, price, land_size, bedrooms, feature, image_url, status
        image_url = f'images/{sanitized_name}'
        cursor.execute("""
            INSERT INTO properties (title, location, price, land_size, bedrooms, feature, image_url, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (prop['title'], prop['location'], prop['price'], prop['land_size'], prop['bedrooms'], prop['feature'], image_url, 'active'))
    
    conn.commit()
    conn.close()
    print("Database updated successfully with 9 new properties.")

if __name__ == "__main__":
    update_db()
