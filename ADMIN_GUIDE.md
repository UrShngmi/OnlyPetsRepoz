# Admin Panel Guide

## Overview
The OnlyPets application now includes a comprehensive Admin Dashboard that allows administrators to manage pets, services, and products through a modern GUI interface.

## Features

### 1. **Admin Authentication**
- Admin users have a special `is_admin` flag in their user profile
- Admin access is available through the user dropdown menu (click on username in header)
- Only users with admin privileges can see and access the Admin Dashboard

### 2. **Admin Dashboard**
The admin dashboard provides three main management sections:

#### **Pets Management**
- **View All Pets**: See a list of all pets available for adoption
- **Add New Pet**: Create new pet profiles with:
  - Name
  - Species (Dog, Cat, Bird, Other)
  - Breed
  - Age
  - Description
  - Quick Facts (multiple facts, one per line)
  - Image URLs (multiple images, one per line)
- **Edit Pet**: Modify existing pet information
- **Delete Pet**: Remove pets from the system

#### **Services Management**
- **View All Services**: See all available services
- **Add New Service**: Create new services with:
  - Name
  - Description
  - Price (in Philippine Pesos)
  - Duration (in minutes)
  - Activities (multiple activities, one per line)
  - Image URL
- **Edit Service**: Update service details
- **Delete Service**: Remove services

#### **Products Management**
- **View All Products**: See all products in the store
- **Add New Product**: Create new products with:
  - Name
  - Description
  - Price (in Philippine Pesos)
  - Category
  - Stock quantity
  - Image URL
- **Edit Product**: Modify product information
- **Delete Product**: Remove products from inventory

### 3. **Data Persistence**
All changes made through the admin panel are automatically saved to JSON files:
- `data/pets.json` - Pet data
- `data/services.json` - Service data
- `data/products.json` - Product data

Changes are immediately reflected throughout the application.

## Default Admin Account

**Email**: `admin@onlypets.com`  
**Password**: `admin123`

⚠️ **Security Note**: Change the default admin password in production!

## How to Access Admin Panel

1. **Sign In** with admin credentials
2. Click on your **username** in the top-right corner
3. Select **"⚙️ Admin Dashboard"** from the dropdown menu
4. You'll be taken to the Admin Dashboard

## Admin Dashboard Layout

### Left Panel - Item List
- Shows all items in the current category (Pets/Services/Products)
- Each item displays key information
- **Edit** and **Delete** buttons for quick actions

### Right Panel - Form
- Add new items or edit existing ones
- All fields are clearly labeled
- **Save** button to commit changes
- **Cancel** button to discard changes

### Top Navigation
- **Pets** tab - Manage pet adoptions
- **Services** tab - Manage pet services
- **Products** tab - Manage store products

## Data Structure

### Pet Data Format
```json
{
  "id": "pet_01",
  "name": "Buddy",
  "species": "Dog",
  "breed": "Golden Retriever",
  "age": 3,
  "description": "Friendly and energetic...",
  "quick_facts": ["House trained", "Great with kids"],
  "image_urls": [
    "assets/pets/pet_01_buddy/buddy.png",
    "assets/pets/pet_01_buddy/buddy1.png"
  ]
}
```

### Service Data Format
```json
{
  "id": "service_01",
  "name": "Full Grooming Package",
  "description": "Complete pampering session...",
  "price": 1500.00,
  "duration": 120,
  "activities": ["Warm bath", "Haircut", "Nail trim"],
  "image_url": "assets/services/grooming.png"
}
```

### Product Data Format
```json
{
  "id": "prod_01",
  "name": "Premium Dog Food",
  "description": "High-quality nutrition...",
  "price": 2500.00,
  "category": "Food",
  "stock": 50,
  "image": "assets/products/dog_food.png"
}
```

## Image Management

### Image Paths
- All image paths are relative to the project root
- Store images in the appropriate `assets/` subdirectories:
  - `assets/pets/` - Pet images
  - `assets/services/` - Service images
  - `assets/products/` - Product images

### Adding Images
1. Place image files in the correct assets folder
2. Use relative paths in the admin forms (e.g., `assets/pets/pet_13_max/max.png`)
3. For pets, you can add multiple images (one URL per line)

## Best Practices

### 1. **Data Entry**
- Use clear, descriptive names
- Write detailed descriptions for better user experience
- Keep quick facts concise and informative
- Verify image paths before saving

### 2. **Pricing**
- Enter prices in Philippine Pesos (₱)
- Use decimal format (e.g., 1500.00)
- Be consistent with pricing across similar items

### 3. **Images**
- Use high-quality images
- Maintain consistent image dimensions
- Name image files descriptively
- Store images in organized folders

### 4. **Deletion**
- Confirm before deleting items
- Deletions are permanent
- Check if items are referenced elsewhere before deleting

## Troubleshooting

### Issue: Changes not appearing
- **Solution**: Refresh the page by navigating away and back
- The app automatically reloads data from JSON files

### Issue: Image not displaying
- **Solution**: Verify the image path is correct and the file exists
- Check that the path is relative to the project root
- Ensure image file format is supported (PNG, JPG, etc.)

### Issue: Cannot access admin panel
- **Solution**: Verify you're logged in with an admin account
- Check that `is_admin: true` in your user data

### Issue: Error saving data
- **Solution**: Check that all required fields are filled
- Verify numeric fields contain valid numbers
- Ensure JSON files are not corrupted

## Creating Additional Admin Users

To create more admin users:

1. Open `data/users.json`
2. Add a new user entry with `"is_admin": true`
3. Example:
```json
{
  "id": "admin002",
  "email": "admin2@onlypets.com",
  "username": "Admin2",
  "profile_picture": "assets/default_profile.png",
  "password": "securepassword",
  "is_admin": true,
  "is_current": false
}
```

## Security Considerations

⚠️ **Important Security Notes**:

1. **Passwords**: Currently stored in plain text - implement hashing in production
2. **Admin Access**: Restrict admin credentials carefully
3. **Data Backup**: Regularly backup JSON data files
4. **File Permissions**: Ensure data files have appropriate permissions
5. **Input Validation**: The system validates basic input, but always verify data

## Future Enhancements

Potential improvements for the admin panel:
- Image upload functionality (currently uses file paths)
- Bulk operations (import/export CSV)
- Activity logs for admin actions
- Role-based permissions (super admin, moderator, etc.)
- Data validation and constraints
- Search and filter capabilities
- Analytics and reporting

## Support

For issues or questions about the admin panel:
1. Check this guide first
2. Review the console for error messages
3. Verify JSON file integrity
4. Check file paths and permissions

---

**Version**: 1.0  
**Last Updated**: 2025-10-07
