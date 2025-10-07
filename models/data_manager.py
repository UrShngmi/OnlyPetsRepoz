"""
Data Manager for CRUD operations on pets, services, and products
Handles JSON persistence for all data entities
"""
import json
import os
from typing import List, Optional, Dict, Any
from datetime import datetime
from models.types import Pet, Service, Product, AdoptionRequest, Booking

class DataManager:
    def __init__(self):
        self.data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
        os.makedirs(self.data_dir, exist_ok=True)
        
        self.pets_file = os.path.join(self.data_dir, 'pets.json')
        self.services_file = os.path.join(self.data_dir, 'services.json')
        self.products_file = os.path.join(self.data_dir, 'products.json')
        self.adoption_requests_file = os.path.join(self.data_dir, 'adoption_requests.json')
        self.bookings_file = os.path.join(self.data_dir, 'bookings.json')
        
        # Initialize files if they don't exist
        self._initialize_data_files()
    
    def _initialize_data_files(self):
        """Initialize data files with default data if they don't exist"""
        if not os.path.exists(self.pets_file):
            self._create_default_pets()
        if not os.path.exists(self.services_file):
            self._create_default_services()
        if not os.path.exists(self.products_file):
            self._create_default_products()
        if not os.path.exists(self.adoption_requests_file):
            self._save_json(self.adoption_requests_file, [])
        if not os.path.exists(self.bookings_file):
            self._save_json(self.bookings_file, [])
    
    def _create_default_pets(self):
        """Create default pets data"""
        default_pets = [
            {"id": "pet_01", "name": "Buddy", "species": "Dog", "breed": "Golden Retriever", "age": 3, 
             "description": "Buddy is a friendly and energetic golden retriever who loves to play fetch and go on long walks. He's great with kids and other pets.", 
             "quick_facts": ["Loves water and swimming", "House trained", "Knows basic commands", "Great with children"],
             "image_urls": ["assets/pets/pet_01_buddy/buddy.png", "assets/pets/pet_01_buddy/buddy1.png", "assets/pets/pet_01_buddy/buddy2.png", "assets/pets/pet_01_buddy/buddy3.png"]},
            {"id": "pet_02", "name": "Whiskers", "species": "Cat", "breed": "Siamese", "age": 2, 
             "description": "Whiskers is an elegant Siamese cat with piercing blue eyes. She's affectionate, vocal, and loves to be the center of attention.", 
             "quick_facts": ["Very talkative", "Enjoys lap time", "Indoor cat", "Playful and curious"],
             "image_urls": ["assets/pets/pet_02_whiskers/whiskers.png", "assets/pets/pet_02_whiskers/whiskers1.png", "assets/pets/pet_02_whiskers/whiskers2.png", "assets/pets/pet_02_whiskers/whiskers3.png"]},
            {"id": "pet_03", "name": "Max", "species": "Dog", "breed": "German Shepherd", "age": 5, 
             "description": "Max is a loyal and intelligent German Shepherd. He's protective, well-trained, and perfect for active families.", 
             "quick_facts": ["Highly trainable", "Protective instinct", "Needs daily exercise", "Great guard dog"],
             "image_urls": ["assets/pets/pet_03_max/max.png", "assets/pets/pet_03_max/max1.png", "assets/pets/pet_03_max/max2.png", "assets/pets/pet_03_max/max3.png"]},
            {"id": "pet_04", "name": "Luna", "species": "Cat", "breed": "Persian", "age": 1, 
             "description": "Luna is a beautiful Persian kitten with soft, fluffy fur. She's gentle, calm, and loves to be pampered.", 
             "quick_facts": ["Requires regular grooming", "Very calm", "Loves soft beds", "Indoor only"],
             "image_urls": ["assets/pets/pet_04_luna/luna.png", "assets/pets/pet_04_luna/luna1.png", "assets/pets/pet_04_luna/luna2.png", "assets/pets/pet_04_luna/luna3.png"]},
            {"id": "pet_05", "name": "Charlie", "species": "Dog", "breed": "Beagle", "age": 4, 
             "description": "Charlie is a sweet beagle with a nose for adventure. He's friendly, loyal, and loves treats!", 
             "quick_facts": ["Good with other dogs", "Loves treats", "Enjoys walks", "Calm temperament"],
             "image_urls": ["assets/pets/pet_05_charlie/charlie.png", "assets/pets/pet_05_charlie/charlie1.png", "assets/pets/pet_05_charlie/charlie2.png", "assets/pets/pet_05_charlie/charlie3.png"]},
            {"id": "pet_06", "name": "Mittens", "species": "Cat", "breed": "Tabby", "age": 4, 
             "description": "Mittens is a sweet tabby cat who loves cuddles and sunny windowsills. She's gentle and independent.", 
             "quick_facts": ["Independent", "Loves sun bathing", "Gentle nature", "Low maintenance"],
             "image_urls": ["assets/pets/pet_06_mittens/mittens.png", "assets/pets/pet_06_mittens/mittens1.png", "assets/pets/pet_06_mittens/mittens2.png", "assets/pets/pet_06_mittens/mittens3.png"]},
            {"id": "pet_07", "name": "Rocky", "species": "Dog", "breed": "Bulldog", "age": 2, 
             "description": "Rocky is a charming English Bulldog with a lovable wrinkly face. He's calm, friendly, and great for apartment living.", 
             "quick_facts": ["Low energy", "Apartment friendly", "Loves naps", "Great companion"],
             "image_urls": ["assets/pets/pet_07_rocky/rocky.png", "assets/pets/pet_07_rocky/rocky1.png", "assets/pets/pet_07_rocky/rocky2.png", "assets/pets/pet_07_rocky/rocky3.png"]},
            {"id": "pet_08", "name": "Tweety", "species": "Bird", "breed": "Canary", "age": 1, 
             "description": "Tweety is a cheerful canary with a beautiful singing voice. Perfect for bird lovers!", 
             "quick_facts": ["Beautiful singer", "Bright yellow color", "Easy to care for", "Social bird"],
             "image_urls": ["assets/pets/pet_08_tweety/tweety.png", "assets/pets/pet_08_tweety/tweety1.png", "assets/pets/pet_08_tweety/tweety2.png", "assets/pets/pet_08_tweety/tweety3.png"]},
            {"id": "pet_09", "name": "Daisy", "species": "Dog", "breed": "Poodle", "age": 2, 
             "description": "Daisy is an intelligent toy poodle with a hypoallergenic coat. She's energetic, smart, and loves to learn tricks.", 
             "quick_facts": ["Hypoallergenic", "Highly intelligent", "Loves tricks", "Great for allergies"],
             "image_urls": ["assets/pets/pet_09_daisy/daisy.png", "assets/pets/pet_09_daisy/daisy1.png", "assets/pets/pet_09_daisy/daisy2.png", "assets/pets/pet_09_daisy/daisy3.png"]},
            {"id": "pet_10", "name": "Shadow", "species": "Cat", "breed": "Black Cat", "age": 5, 
             "description": "Shadow is a mysterious black cat with golden eyes. He's affectionate, calm, and brings good luck!", 
             "quick_facts": ["Sleek black coat", "Very affectionate", "Calm demeanor", "Lucky charm"],
             "image_urls": ["assets/pets/pet_10_shadow/shadow.png", "assets/pets/pet_10_shadow/shadow1.png", "assets/pets/pet_10_shadow/shadow2.png", "assets/pets/pet_10_shadow/shadow3.png"]},
            {"id": "pet_11", "name": "Coco", "species": "Bird", "breed": "Cockatiel", "age": 2, 
             "description": "Coco is a friendly cockatiel who loves to whistle and interact with people. She's social and entertaining.", 
             "quick_facts": ["Loves whistling", "Very social", "Hand-tamed", "Playful character"],
             "image_urls": ["assets/pets/pet_11_coco/coco.png", "assets/pets/pet_11_coco/coco1.png", "assets/pets/pet_11_coco/coco2.png", "assets/pets/pet_11_coco/coco3.png"]},
            {"id": "pet_12", "name": "Bella", "species": "Cat", "breed": "Maine Coon", "age": 3, 
             "description": "Bella is a majestic Maine Coon with a playful personality. She's large, fluffy, and loves interactive toys.", 
             "quick_facts": ["Large breed", "Playful nature", "Good with children", "Dog-like personality"],
             "image_urls": ["assets/pets/pet_12_bella/bella.png", "assets/pets/pet_12_bella/bella1.png", "assets/pets/pet_12_bella/bella2.png", "assets/pets/pet_12_bella/bella3.png"]}
        ]
        self._save_json(self.pets_file, default_pets)
    
    def _create_default_services(self):
        """Create default services data"""
        default_services = [
            {
                "id": "service_01",
                "name": "Full Grooming Package",
                "description": "A complete pampering session for your pet.",
                "price": 1500.00,
                "duration": 120,
                "activities": ["Warm bath", "Haircut", "Nail trim"],
                "image_url": "assets/services/grooming.png"
            },
            {
                "id": "service_02",
                "name": "Annual Health Checkup",
                "description": "A comprehensive veterinary examination.",
                "price": 2500.00,
                "duration": 45,
                "activities": ["Physical exam", "Vaccinations", "Parasite check"],
                "image_url": "assets/services/checkup.png"
            },
            {
                "id": "service_03",
                "name": "Basic Obedience Training",
                "description": "A 4-week group course for essential commands.",
                "price": 8000.00,
                "duration": 60,
                "activities": ["Sit, stay, come", "Leash manners", "Socialization"],
                "image_url": "assets/services/training.png"
            },
            {
                "id": "service_04",
                "name": "Pet Sitting (Per Day)",
                "description": "Peace of mind while you're away.",
                "price": 1000.00,
                "duration": 1440,
                "activities": ["Two walks", "Playtime", "Feeding"],
                "image_url": "assets/services/sitting.png"
            },
            {
                "id": "service_05",
                "name": "Dog Walking (30 min)",
                "description": "A refreshing 30-minute walk for your dog.",
                "price": 500.00,
                "duration": 30,
                "activities": ["30-min walk", "Water break", "Paw wipe-down"],
                "image_url": "assets/services/walking.png"
            }
        ]
        self._save_json(self.services_file, default_services)
    
    def _create_default_products(self):
        """Create default products data"""
        default_products = [
            {
                "id": "prod_01",
                "name": "Premium Dog Food",
                "description": "High-quality nutrition for your dog",
                "price": 2500.00,
                "category": "Food",
                "stock": 50,
                "image": "assets/products/dog_food.png"
            },
            {
                "id": "prod_02",
                "name": "Cat Scratching Post",
                "description": "Durable scratching post for cats",
                "price": 1800.00,
                "category": "Toys",
                "stock": 30,
                "image": "assets/products/scratching_post.png"
            },
            {
                "id": "prod_03",
                "name": "Pet Carrier",
                "description": "Comfortable carrier for travel",
                "price": 3500.00,
                "category": "Accessories",
                "stock": 20,
                "image": "assets/products/carrier.png"
            },
            {
                "id": "prod_04",
                "name": "Dog Leash & Collar Set",
                "description": "Stylish and durable leash and collar",
                "price": 1200.00,
                "category": "Accessories",
                "stock": 40,
                "image": "assets/products/leash_collar.png"
            },
            {
                "id": "prod_05",
                "name": "Cat Litter Box",
                "description": "Easy-to-clean litter box",
                "price": 1500.00,
                "category": "Accessories",
                "stock": 25,
                "image": "assets/products/litter_box.png"
            },
            {
                "id": "prod_06",
                "name": "Pet Bed",
                "description": "Comfortable orthopedic pet bed",
                "price": 2800.00,
                "category": "Furniture",
                "stock": 15,
                "image": "assets/products/pet_bed.png"
            }
        ]
        self._save_json(self.products_file, default_products)
    
    def _load_json(self, file_path: str) -> List[Dict[str, Any]]:
        """Load data from JSON file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading {file_path}: {e}")
            return []
    
    def _save_json(self, file_path: str, data: List[Dict[str, Any]]):
        """Save data to JSON file"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving {file_path}: {e}")
    
    # Pet CRUD operations
    def get_all_pets(self) -> List[Pet]:
        """Get all pets"""
        pets_data = self._load_json(self.pets_file)
        return [Pet(**pet) for pet in pets_data]
    
    def get_pet_by_id(self, pet_id: str) -> Optional[Pet]:
        """Get pet by ID"""
        pets_data = self._load_json(self.pets_file)
        pet_data = next((p for p in pets_data if p['id'] == pet_id), None)
        return Pet(**pet_data) if pet_data else None
    
    def add_pet(self, pet_data: Dict[str, Any]) -> bool:
        """Add a new pet"""
        try:
            pets_data = self._load_json(self.pets_file)
            
            # Generate new ID
            existing_ids = [int(p['id'].split('_')[1]) for p in pets_data if p['id'].startswith('pet_')]
            new_id = max(existing_ids) + 1 if existing_ids else 1
            pet_data['id'] = f"pet_{new_id:02d}"
            
            pets_data.append(pet_data)
            self._save_json(self.pets_file, pets_data)
            return True
        except Exception as e:
            print(f"Error adding pet: {e}")
            return False
    
    def update_pet(self, pet_id: str, pet_data: Dict[str, Any]) -> bool:
        """Update an existing pet"""
        try:
            pets_data = self._load_json(self.pets_file)
            index = next((i for i, p in enumerate(pets_data) if p['id'] == pet_id), None)
            
            if index is not None:
                pet_data['id'] = pet_id  # Preserve ID
                pets_data[index] = pet_data
                self._save_json(self.pets_file, pets_data)
                return True
            return False
        except Exception as e:
            print(f"Error updating pet: {e}")
            return False
    
    def delete_pet(self, pet_id: str) -> bool:
        """Delete a pet"""
        try:
            pets_data = self._load_json(self.pets_file)
            pets_data = [p for p in pets_data if p['id'] != pet_id]
            self._save_json(self.pets_file, pets_data)
            return True
        except Exception as e:
            print(f"Error deleting pet: {e}")
            return False
    
    # Service CRUD operations
    def get_all_services(self) -> List[Service]:
        """Get all services"""
        services_data = self._load_json(self.services_file)
        return [Service(**service) for service in services_data]
    
    def get_service_by_id(self, service_id: str) -> Optional[Service]:
        """Get service by ID"""
        services_data = self._load_json(self.services_file)
        service_data = next((s for s in services_data if s['id'] == service_id), None)
        return Service(**service_data) if service_data else None
    
    def add_service(self, service_data: Dict[str, Any]) -> bool:
        """Add a new service"""
        try:
            services_data = self._load_json(self.services_file)
            
            # Generate new ID
            existing_ids = [int(s['id'].split('_')[1]) for s in services_data if s['id'].startswith('service_')]
            new_id = max(existing_ids) + 1 if existing_ids else 1
            service_data['id'] = f"service_{new_id:02d}"
            
            services_data.append(service_data)
            self._save_json(self.services_file, services_data)
            return True
        except Exception as e:
            print(f"Error adding service: {e}")
            return False
    
    def update_service(self, service_id: str, service_data: Dict[str, Any]) -> bool:
        """Update an existing service"""
        try:
            services_data = self._load_json(self.services_file)
            index = next((i for i, s in enumerate(services_data) if s['id'] == service_id), None)
            
            if index is not None:
                service_data['id'] = service_id  # Preserve ID
                services_data[index] = service_data
                self._save_json(self.services_file, services_data)
                return True
            return False
        except Exception as e:
            print(f"Error updating service: {e}")
            return False
    
    def delete_service(self, service_id: str) -> bool:
        """Delete a service"""
        try:
            services_data = self._load_json(self.services_file)
            services_data = [s for s in services_data if s['id'] != service_id]
            self._save_json(self.services_file, services_data)
            return True
        except Exception as e:
            print(f"Error deleting service: {e}")
            return False
    
    # Product CRUD operations
    def get_all_products(self) -> List[Product]:
        """Get all products"""
        products_data = self._load_json(self.products_file)
        return [Product(**product) for product in products_data]
    
    def get_product_by_id(self, product_id: str) -> Optional[Product]:
        """Get product by ID"""
        products_data = self._load_json(self.products_file)
        product_data = next((p for p in products_data if p['id'] == product_id), None)
        return Product(**product_data) if product_data else None
    
    def add_product(self, product_data: Dict[str, Any]) -> bool:
        """Add a new product"""
        try:
            products_data = self._load_json(self.products_file)
            
            # Generate new ID
            existing_ids = [int(p['id'].split('_')[1]) for p in products_data if p['id'].startswith('prod_')]
            new_id = max(existing_ids) + 1 if existing_ids else 1
            product_data['id'] = f"prod_{new_id:02d}"
            
            products_data.append(product_data)
            self._save_json(self.products_file, products_data)
            return True
        except Exception as e:
            print(f"Error adding product: {e}")
            return False
    
    def update_product(self, product_id: str, product_data: Dict[str, Any]) -> bool:
        """Update an existing product"""
        try:
            products_data = self._load_json(self.products_file)
            index = next((i for i, p in enumerate(products_data) if p['id'] == product_id), None)
            
            if index is not None:
                product_data['id'] = product_id  # Preserve ID
                products_data[index] = product_data
                self._save_json(self.products_file, products_data)
                return True
            return False
        except Exception as e:
            print(f"Error updating product: {e}")
            return False
    
    def delete_product(self, product_id: str) -> bool:
        """Delete a product"""
        try:
            products_data = self._load_json(self.products_file)
            products_data = [p for p in products_data if p['id'] != product_id]
            self._save_json(self.products_file, products_data)
            return True
        except Exception as e:
            print(f"Error deleting product: {e}")
            return False
    
    # Adoption Request CRUD operations
    def get_all_adoption_requests(self) -> List[AdoptionRequest]:
        """Get all adoption requests"""
        requests_data = self._load_json(self.adoption_requests_file)
        return [AdoptionRequest(**req) for req in requests_data]
    
    def get_adoption_request_by_id(self, request_id: str) -> Optional[AdoptionRequest]:
        """Get adoption request by ID"""
        requests_data = self._load_json(self.adoption_requests_file)
        request_data = next((r for r in requests_data if r['id'] == request_id), None)
        return AdoptionRequest(**request_data) if request_data else None
    
    def add_adoption_request(self, request_data: Dict[str, Any]) -> bool:
        """Add a new adoption request"""
        try:
            requests_data = self._load_json(self.adoption_requests_file)
            
            # Generate new ID
            existing_ids = [int(r['id'].split('_')[1]) for r in requests_data if r['id'].startswith('adopt_')]
            new_id = max(existing_ids) + 1 if existing_ids else 1
            request_data['id'] = f"adopt_{new_id:04d}"
            
            requests_data.append(request_data)
            self._save_json(self.adoption_requests_file, requests_data)
            return True
        except Exception as e:
            print(f"Error adding adoption request: {e}")
            return False
    
    def update_adoption_request(self, request_id: str, request_data: Dict[str, Any]) -> bool:
        """Update an existing adoption request"""
        try:
            requests_data = self._load_json(self.adoption_requests_file)
            index = next((i for i, r in enumerate(requests_data) if r['id'] == request_id), None)
            
            if index is not None:
                request_data['id'] = request_id  # Preserve ID
                requests_data[index] = request_data
                self._save_json(self.adoption_requests_file, requests_data)
                return True
            return False
        except Exception as e:
            print(f"Error updating adoption request: {e}")
            return False
    
    def delete_adoption_request(self, request_id: str) -> bool:
        """Delete an adoption request"""
        try:
            requests_data = self._load_json(self.adoption_requests_file)
            requests_data = [r for r in requests_data if r['id'] != request_id]
            self._save_json(self.adoption_requests_file, requests_data)
            return True
        except Exception as e:
            print(f"Error deleting adoption request: {e}")
            return False
    
    # Booking CRUD operations
    def get_all_bookings(self) -> List[Booking]:
        """Get all bookings"""
        bookings_data = self._load_json(self.bookings_file)
        return [Booking(**booking) for booking in bookings_data]
    
    def get_booking_by_id(self, booking_id: str) -> Optional[Booking]:
        """Get booking by ID"""
        bookings_data = self._load_json(self.bookings_file)
        booking_data = next((b for b in bookings_data if b['id'] == booking_id), None)
        return Booking(**booking_data) if booking_data else None
    
    def add_booking(self, booking_data: Dict[str, Any]) -> bool:
        """Add a new booking"""
        try:
            bookings_data = self._load_json(self.bookings_file)
            
            # Generate new ID if not provided
            if 'id' not in booking_data or not booking_data['id']:
                existing_ids = [int(b['id'].split('_')[1]) for b in bookings_data if b.get('id', '').startswith('book_')]
                new_id = max(existing_ids) + 1 if existing_ids else 1
                booking_data['id'] = f"book_{new_id:04d}"
            
            bookings_data.append(booking_data)
            self._save_json(self.bookings_file, bookings_data)
            return True
        except Exception as e:
            print(f"Error adding booking: {e}")
            return False
    
    def update_booking(self, booking_id: str, booking_data: Dict[str, Any]) -> bool:
        """Update an existing booking"""
        try:
            bookings_data = self._load_json(self.bookings_file)
            index = next((i for i, b in enumerate(bookings_data) if b['id'] == booking_id), None)
            
            if index is not None:
                booking_data['id'] = booking_id  # Preserve ID
                bookings_data[index] = booking_data
                self._save_json(self.bookings_file, bookings_data)
                return True
            return False
        except Exception as e:
            print(f"Error updating booking: {e}")
            return False
    
    def delete_booking(self, booking_id: str) -> bool:
        """Delete a booking"""
        try:
            bookings_data = self._load_json(self.bookings_file)
            bookings_data = [b for b in bookings_data if b['id'] != booking_id]
            self._save_json(self.bookings_file, bookings_data)
            return True
        except Exception as e:
            print(f"Error deleting booking: {e}")
            return False

# Global data manager instance
data_manager = DataManager()
