import sqlite3
import os
import random

db_path = r'e:\Real state managment\instance\real_estate.db'

# Configuration
REGIONS = {
    'Hubli': ['Vidyanagar', 'Deshpandenagar', 'Old hubli'],
    'Dharwad': ['Gandhinagar', 'New bus stand'],
    'Mysore': ['Rajarajeshwari Nagar', 'Yandahalli'],
    'Dandeli': ['Kali river']
}

def get_property_category(title, image_url):
    title_lower = title.lower()
    image_lower = image_url.lower()
    
    if 'resort' in title_lower or 'resort' in image_lower:
        return 'Resort'
    elif 'villa' in title_lower or 'villa' in image_lower:
        return 'Villa'
    elif 'flat' in title_lower or 'apartment' in title_lower or 'flat' in image_lower or 'apartment' in image_lower:
        return 'Flat'
    elif 'house' in title_lower or 'dwelling' in title_lower or 'house' in image_lower:
        return 'House'
    return 'House' # Default

def update_locations():
    if not os.path.exists(db_path):
        print("Database not found")
        return

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM properties")
    properties = cursor.fetchall()
    
    print(f"Updating {len(properties)} properties...")
    
    for prop in properties:
        category = get_property_category(prop['title'], prop['image_url'])
        
        # Determine City
        if category == 'House':
            city = random.choice(['Dharwad', 'Mysore'])
        elif category == 'Resort':
            city = 'Dandeli'
        elif category == 'Villa' or category == 'Flat':
            city = random.choice(['Hubli', 'Mysore'])
        else:
            city = 'Hubli'
            
        # Determine Region
        region = random.choice(REGIONS[city])
        
        # Final location string
        new_location = f"{region}, {city}"
        
        cursor.execute("UPDATE properties SET location = ? WHERE id = ?", (new_location, prop['id']))
        print(f"Updated ID {prop['id']}: Category={category} -> {new_location}")
        
    conn.commit()
    conn.close()
    print("Database update complete.")

if __name__ == "__main__":
    update_locations()
