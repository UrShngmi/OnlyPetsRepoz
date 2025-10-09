"""
MySQL Data Manager for CRUD operations on pets, services, and products
Handles MySQL database persistence for all data entities
"""
import json
from typing import List, Optional, Dict, Any
from datetime import datetime
from models.types import Pet, Service, Product, AdoptionRequest, Booking
from data.db_config import DatabaseConfig
from mysql.connector import Error

class MySQLDataManager:
    def __init__(self):
        """Initialize MySQL Data Manager"""
        # Ensure database is initialized
        DatabaseConfig.initialize_database()
        
        # Populate with default data if tables are empty
        self._populate_default_data()
    
    def _get_connection(self):
        """Get database connection"""
        return DatabaseConfig.get_connection()
    
    def _populate_default_data(self):
        """Populate database with default data if empty"""
        try:
            conn = self._get_connection()
            if not conn:
                return
            
            cursor = conn.cursor()
            
            # Check if pets table is empty
            cursor.execute("SELECT COUNT(*) FROM pets")
            pet_count = cursor.fetchone()[0]
            
            if pet_count == 0:
                self._insert_default_pets(cursor)
            
            # Check if services table is empty
            cursor.execute("SELECT COUNT(*) FROM services")
            service_count = cursor.fetchone()[0]
            
            if service_count == 0:
                self._insert_default_services(cursor)
            
            # Check if products table is empty
            cursor.execute("SELECT COUNT(*) FROM products")
            product_count = cursor.fetchone()[0]
            
            if product_count == 0:
                self._insert_default_products(cursor)
            
            # Check if users table is empty and insert default admin user
            cursor.execute("SELECT COUNT(*) FROM users")
            user_count = cursor.fetchone()[0]
            
            if user_count == 0:
                self._insert_default_admin_user(cursor)
            
            conn.commit()
            cursor.close()
            conn.close()
            
        except Error as e:
            print(f"Error populating default data: {e}")
    
    def _insert_default_pets(self, cursor):
        """Insert default pets data"""
        default_pets = [
            ("pet_01", "Buddy", "Dog", "Golden Retriever", 3, 
             "Buddy is a friendly and energetic golden retriever who loves to play fetch and go on long walks. He's great with kids and other pets.",
             json.dumps(["Loves water and swimming", "House trained", "Knows basic commands", "Great with children"]),
             json.dumps(["assets/pets/pet_01_buddy/buddy.png", "assets/pets/pet_01_buddy/buddy1.png", "assets/pets/pet_01_buddy/buddy2.png", "assets/pets/pet_01_buddy/buddy3.png"])),
            ("pet_02", "Whiskers", "Cat", "Siamese", 2,
             "Whiskers is an elegant Siamese cat with piercing blue eyes. She's affectionate, vocal, and loves to be the center of attention.",
             json.dumps(["Very talkative", "Enjoys lap time", "Indoor cat", "Playful and curious"]),
             json.dumps(["assets/pets/pet_02_whiskers/whiskers.png", "assets/pets/pet_02_whiskers/whiskers1.png", "assets/pets/pet_02_whiskers/whiskers2.png", "assets/pets/pet_02_whiskers/whiskers3.png"])),
            ("pet_03", "Max", "Dog", "German Shepherd", 5,
             "Max is a loyal and intelligent German Shepherd. He's protective, well-trained, and perfect for active families.",
             json.dumps(["Highly trainable", "Protective instinct", "Needs daily exercise", "Great guard dog"]),
             json.dumps(["assets/pets/pet_03_max/max.png", "assets/pets/pet_03_max/max1.png", "assets/pets/pet_03_max/max2.png", "assets/pets/pet_03_max/max3.png"])),
            ("pet_04", "Luna", "Cat", "Persian", 1,
             "Luna is a beautiful Persian kitten with soft, fluffy fur. She's gentle, calm, and loves to be pampered.",
             json.dumps(["Requires regular grooming", "Very calm", "Loves soft beds", "Indoor only"]),
             json.dumps(["assets/pets/pet_04_luna/luna.png", "assets/pets/pet_04_luna/luna1.png", "assets/pets/pet_04_luna/luna2.png", "assets/pets/pet_04_luna/luna3.png"])),
            ("pet_05", "Charlie", "Dog", "Beagle", 4,
             "Charlie is a sweet beagle with a nose for adventure. He's friendly, loyal, and loves treats!",
             json.dumps(["Good with other dogs", "Loves treats", "Enjoys walks", "Calm temperament"]),
             json.dumps(["assets/pets/pet_05_charlie/charlie.png", "assets/pets/pet_05_charlie/charlie1.png", "assets/pets/pet_05_charlie/charlie2.png", "assets/pets/pet_05_charlie/charlie3.png"])),
            ("pet_06", "Mittens", "Cat", "Tabby", 4,
             "Mittens is a sweet tabby cat who loves cuddles and sunny windowsills. She's gentle and independent.",
             json.dumps(["Independent", "Loves sun bathing", "Gentle nature", "Low maintenance"]),
             json.dumps(["assets/pets/pet_06_mittens/mittens.png", "assets/pets/pet_06_mittens/mittens1.png", "assets/pets/pet_06_mittens/mittens2.png", "assets/pets/pet_06_mittens/mittens3.png"])),
            ("pet_07", "Rocky", "Dog", "Bulldog", 2,
             "Rocky is a charming English Bulldog with a lovable wrinkly face. He's calm, friendly, and great for apartment living.",
             json.dumps(["Low energy", "Apartment friendly", "Loves naps", "Great companion"]),
             json.dumps(["assets/pets/pet_07_rocky/rocky.png", "assets/pets/pet_07_rocky/rocky1.png", "assets/pets/pet_07_rocky/rocky2.png", "assets/pets/pet_07_rocky/rocky3.png"])),
            ("pet_08", "Tweety", "Bird", "Canary", 1,
             "Tweety is a cheerful canary with a beautiful singing voice. Perfect for bird lovers!",
             json.dumps(["Beautiful singer", "Bright yellow color", "Easy to care for", "Social bird"]),
             json.dumps(["assets/pets/pet_08_tweety/tweety.png", "assets/pets/pet_08_tweety/tweety1.png", "assets/pets/pet_08_tweety/tweety2.png", "assets/pets/pet_08_tweety/tweety3.png"])),
            ("pet_09", "Daisy", "Dog", "Poodle", 2,
             "Daisy is an intelligent toy poodle with a hypoallergenic coat. She's energetic, smart, and loves to learn tricks.",
             json.dumps(["Hypoallergenic", "Highly intelligent", "Loves tricks", "Great for allergies"]),
             json.dumps(["assets/pets/pet_09_daisy/daisy.png", "assets/pets/pet_09_daisy/daisy1.png", "assets/pets/pet_09_daisy/daisy2.png", "assets/pets/pet_09_daisy/daisy3.png"])),
            ("pet_10", "Shadow", "Cat", "Black Cat", 5,
             "Shadow is a mysterious black cat with golden eyes. He's affectionate, calm, and brings good luck!",
             json.dumps(["Sleek black coat", "Very affectionate", "Calm demeanor", "Lucky charm"]),
             json.dumps(["assets/pets/pet_10_shadow/shadow.png", "assets/pets/pet_10_shadow/shadow1.png", "assets/pets/pet_10_shadow/shadow2.png", "assets/pets/pet_10_shadow/shadow3.png"])),
            ("pet_11", "Coco", "Bird", "Cockatiel", 2,
             "Coco is a friendly cockatiel who loves to whistle and interact with people. She's social and entertaining.",
             json.dumps(["Loves whistling", "Very social", "Hand-tamed", "Playful character"]),
             json.dumps(["assets/pets/pet_11_coco/coco.png", "assets/pets/pet_11_coco/coco1.png", "assets/pets/pet_11_coco/coco2.png", "assets/pets/pet_11_coco/coco3.png"])),
            ("pet_12", "Bella", "Cat", "Maine Coon", 3,
             "Bella is a majestic Maine Coon with a playful personality. She's large, fluffy, and loves interactive toys.",
             json.dumps(["Large breed", "Playful nature", "Good with children", "Dog-like personality"]),
             json.dumps(["assets/pets/pet_12_bella/bella.png", "assets/pets/pet_12_bella/bella1.png", "assets/pets/pet_12_bella/bella2.png", "assets/pets/pet_12_bella/bella3.png"]))
        ]
        
        cursor.executemany("""
            INSERT INTO pets (id, name, species, breed, age, description, quick_facts, image_urls)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, default_pets)
    
    def _insert_default_services(self, cursor):
        """Insert default services data"""
        default_services = [
            ("service_01", "Full Grooming Package", "A complete pampering session for your pet.", 1500.00, 120,
             json.dumps(["Warm bath", "Haircut", "Nail trim"]), "assets/services/grooming.png"),
            ("service_02", "Annual Health Checkup", "A comprehensive veterinary examination.", 2500.00, 45,
             json.dumps(["Physical exam", "Vaccinations", "Parasite check"]), "assets/services/checkup.png"),
            ("service_03", "Basic Obedience Training", "A 4-week group course for essential commands.", 8000.00, 60,
             json.dumps(["Sit, stay, come", "Leash manners", "Socialization"]), "assets/services/training.png"),
            ("service_04", "Pet Sitting (Per Day)", "Peace of mind while you're away.", 1000.00, 1440,
             json.dumps(["Two walks", "Playtime", "Feeding"]), "assets/services/sitting.png"),
            ("service_05", "Dog Walking (30 min)", "A refreshing 30-minute walk for your dog.", 500.00, 30,
             json.dumps(["30-min walk", "Water break", "Paw wipe-down"]), "assets/services/walking.png")
        ]
        
        cursor.executemany("""
            INSERT INTO services (id, name, description, price, duration, activities, image_url)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, default_services)
    
    def _insert_default_products(self, cursor):
        """Insert default products data"""
        default_products = [
            ("prod_01", "Premium Dog Food", "High-quality nutrition for your dog", 2500.00, "Food", 50, "assets/products/dog_food.png"),
            ("prod_02", "Cat Scratching Post", "Durable scratching post for cats", 1800.00, "Toys", 30, "assets/products/scratching_post.png"),
            ("prod_03", "Pet Carrier", "Comfortable carrier for travel", 3500.00, "Accessories", 20, "assets/products/carrier.png"),
            ("prod_04", "Dog Leash & Collar Set", "Stylish and durable leash and collar", 1200.00, "Accessories", 40, "assets/products/leash_collar.png"),
            ("prod_05", "Cat Litter Box", "Easy-to-clean litter box", 1500.00, "Accessories", 25, "assets/products/litter_box.png"),
            ("prod_06", "Pet Bed", "Comfortable orthopedic pet bed", 2800.00, "Furniture", 15, "assets/products/pet_bed.png")
        ]
        
        cursor.executemany("""
            INSERT INTO products (id, name, description, price, category, stock, image)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, default_products)
    
    def _insert_default_admin_user(self, cursor):
        """Insert default admin user"""
        from config.admin_config import AdminConfig
        
        admin_data = AdminConfig.get_admin_data()
        default_admin = (
            admin_data["id"],
            admin_data["email"],
            admin_data["username"],
            admin_data["password"],
            admin_data["profile_picture"],
            admin_data["is_admin"],
            admin_data["is_current"]
        )
        
        cursor.execute("""
            INSERT INTO users (id, email, username, password, profile_picture, is_admin, is_current)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, default_admin)
        
        print("Default admin user created successfully!")
        AdminConfig.print_credentials()
    
    # Pet CRUD operations
    def get_all_pets(self) -> List[Pet]:
        """Get all pets"""
        try:
            conn = self._get_connection()
            if not conn:
                return []
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM pets ORDER BY created_at ASC")
            pets_data = cursor.fetchall()
            cursor.close()
            conn.close()
            
            pets = []
            for pet_data in pets_data:
                pet_data['quick_facts'] = json.loads(pet_data['quick_facts']) if pet_data['quick_facts'] else []
                pet_data['image_urls'] = json.loads(pet_data['image_urls']) if pet_data['image_urls'] else []
                # Remove database-only fields
                pet_data.pop('created_at', None)
                pets.append(Pet(**pet_data))
            
            return pets
        except Error as e:
            print(f"Error getting pets: {e}")
            return []
    
    def get_pet_by_id(self, pet_id: str) -> Optional[Pet]:
        """Get pet by ID"""
        try:
            conn = self._get_connection()
            if not conn:
                return None
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM pets WHERE id = %s", (pet_id,))
            pet_data = cursor.fetchone()
            cursor.close()
            conn.close()
            
            if pet_data:
                pet_data['quick_facts'] = json.loads(pet_data['quick_facts']) if pet_data['quick_facts'] else []
                pet_data['image_urls'] = json.loads(pet_data['image_urls']) if pet_data['image_urls'] else []
                pet_data.pop('created_at', None)
                return Pet(**pet_data)
            return None
        except Error as e:
            print(f"Error getting pet: {e}")
            return None
    
    def add_pet(self, pet_data: Dict[str, Any]) -> bool:
        """Add a new pet"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            
            # Generate new ID
            cursor.execute("SELECT id FROM pets WHERE id LIKE 'pet_%' ORDER BY id DESC LIMIT 1")
            result = cursor.fetchone()
            if result:
                last_id = int(result[0].split('_')[1])
                new_id = f"pet_{last_id + 1:02d}"
            else:
                new_id = "pet_01"
            
            pet_data['id'] = new_id
            
            cursor.execute("""
                INSERT INTO pets (id, name, species, breed, age, description, quick_facts, image_urls)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                pet_data['id'],
                pet_data['name'],
                pet_data['species'],
                pet_data['breed'],
                pet_data['age'],
                pet_data.get('description', ''),
                json.dumps(pet_data.get('quick_facts', [])),
                json.dumps(pet_data.get('image_urls', []))
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error adding pet: {e}")
            return False
    
    def update_pet(self, pet_id: str, pet_data: Dict[str, Any]) -> bool:
        """Update an existing pet"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE pets 
                SET name = %s, species = %s, breed = %s, age = %s, 
                    description = %s, quick_facts = %s, image_urls = %s
                WHERE id = %s
            """, (
                pet_data['name'],
                pet_data['species'],
                pet_data['breed'],
                pet_data['age'],
                pet_data.get('description', ''),
                json.dumps(pet_data.get('quick_facts', [])),
                json.dumps(pet_data.get('image_urls', [])),
                pet_id
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error updating pet: {e}")
            return False
    
    def delete_pet(self, pet_id: str) -> bool:
        """Delete a pet"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("DELETE FROM pets WHERE id = %s", (pet_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error deleting pet: {e}")
            return False
    
    # Service CRUD operations
    def get_all_services(self) -> List[Service]:
        """Get all services"""
        try:
            conn = self._get_connection()
            if not conn:
                return []
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM services ORDER BY created_at DESC")
            services_data = cursor.fetchall()
            cursor.close()
            conn.close()
            
            services = []
            for service_data in services_data:
                service_data['activities'] = json.loads(service_data['activities']) if service_data['activities'] else []
                service_data.pop('created_at', None)
                services.append(Service(**service_data))
            
            return services
        except Error as e:
            print(f"Error getting services: {e}")
            return []
    
    def get_service_by_id(self, service_id: str) -> Optional[Service]:
        """Get service by ID"""
        try:
            conn = self._get_connection()
            if not conn:
                return None
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM services WHERE id = %s", (service_id,))
            service_data = cursor.fetchone()
            cursor.close()
            conn.close()
            
            if service_data:
                service_data['activities'] = json.loads(service_data['activities']) if service_data['activities'] else []
                service_data.pop('created_at', None)
                return Service(**service_data)
            return None
        except Error as e:
            print(f"Error getting service: {e}")
            return None
    
    def add_service(self, service_data: Dict[str, Any]) -> bool:
        """Add a new service"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            
            # Generate new ID
            cursor.execute("SELECT id FROM services WHERE id LIKE 'service_%' ORDER BY id DESC LIMIT 1")
            result = cursor.fetchone()
            if result:
                last_id = int(result[0].split('_')[1])
                new_id = f"service_{last_id + 1:02d}"
            else:
                new_id = "service_01"
            
            service_data['id'] = new_id
            
            cursor.execute("""
                INSERT INTO services (id, name, description, price, duration, activities, image_url)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                service_data['id'],
                service_data['name'],
                service_data.get('description', ''),
                service_data['price'],
                service_data['duration'],
                json.dumps(service_data.get('activities', [])),
                service_data.get('image_url', '')
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error adding service: {e}")
            return False
    
    def update_service(self, service_id: str, service_data: Dict[str, Any]) -> bool:
        """Update an existing service"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE services 
                SET name = %s, description = %s, price = %s, duration = %s, 
                    activities = %s, image_url = %s
                WHERE id = %s
            """, (
                service_data['name'],
                service_data.get('description', ''),
                service_data['price'],
                service_data['duration'],
                json.dumps(service_data.get('activities', [])),
                service_data.get('image_url', ''),
                service_id
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error updating service: {e}")
            return False
    
    def delete_service(self, service_id: str) -> bool:
        """Delete a service"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("DELETE FROM services WHERE id = %s", (service_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error deleting service: {e}")
            return False
    
    # Product CRUD operations
    def get_all_products(self) -> List[Product]:
        """Get all products"""
        try:
            conn = self._get_connection()
            if not conn:
                return []
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM products ORDER BY created_at DESC")
            products_data = cursor.fetchall()
            cursor.close()
            conn.close()
            
            products = []
            for product_data in products_data:
                product_data.pop('created_at', None)
                products.append(Product(**product_data))
            return products
        except Error as e:
            print(f"Error getting products: {e}")
            return []
    
    def get_product_by_id(self, product_id: str) -> Optional[Product]:
        """Get product by ID"""
        try:
            conn = self._get_connection()
            if not conn:
                return None
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM products WHERE id = %s", (product_id,))
            product_data = cursor.fetchone()
            cursor.close()
            conn.close()
            
            if product_data:
                product_data.pop('created_at', None)
                return Product(**product_data)
            return None
        except Error as e:
            print(f"Error getting product: {e}")
            return None
    
    def add_product(self, product_data: Dict[str, Any]) -> bool:
        """Add a new product"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            
            # Generate new ID
            cursor.execute("SELECT id FROM products WHERE id LIKE 'prod_%' ORDER BY id DESC LIMIT 1")
            result = cursor.fetchone()
            if result:
                last_id = int(result[0].split('_')[1])
                new_id = f"prod_{last_id + 1:02d}"
            else:
                new_id = "prod_01"
            
            product_data['id'] = new_id
            
            cursor.execute("""
                INSERT INTO products (id, name, description, price, category, stock, image)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                product_data['id'],
                product_data['name'],
                product_data.get('description', ''),
                product_data['price'],
                product_data.get('category', ''),
                product_data.get('stock', 0),
                product_data.get('image', '')
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error adding product: {e}")
            return False
    
    def update_product(self, product_id: str, product_data: Dict[str, Any]) -> bool:
        """Update an existing product"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE products 
                SET name = %s, description = %s, price = %s, category = %s, 
                    stock = %s, image = %s
                WHERE id = %s
            """, (
                product_data['name'],
                product_data.get('description', ''),
                product_data['price'],
                product_data.get('category', ''),
                product_data.get('stock', 0),
                product_data.get('image', ''),
                product_id
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error updating product: {e}")
            return False
    
    def delete_product(self, product_id: str) -> bool:
        """Delete a product"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("DELETE FROM products WHERE id = %s", (product_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error deleting product: {e}")
            return False
    
    # Adoption Request CRUD operations
    def get_all_adoption_requests(self) -> List[AdoptionRequest]:
        """Get all adoption requests"""
        try:
            conn = self._get_connection()
            if not conn:
                return []
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM adoption_requests ORDER BY created_at DESC")
            requests_data = cursor.fetchall()
            cursor.close()
            conn.close()
            
            # Convert dates to strings and handle None values
            for req in requests_data:
                if req.get('visit_date'):
                    req['visit_date'] = str(req['visit_date'])
                else:
                    req['visit_date'] = ""
                if req.get('created_at'):
                    req['created_at'] = str(req['created_at'])
                else:
                    req['created_at'] = ""
                # Ensure all fields have defaults
                req['visit_time'] = req.get('visit_time') or ""
                req['admin_notes'] = req.get('admin_notes') or ""
                req['reason'] = req.get('reason') or ""
            
            return [AdoptionRequest(**req) for req in requests_data]
        except Error as e:
            print(f"Error getting adoption requests: {e}")
            return []
    
    def get_adoption_request_by_id(self, request_id: str) -> Optional[AdoptionRequest]:
        """Get adoption request by ID"""
        try:
            conn = self._get_connection()
            if not conn:
                return None
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM adoption_requests WHERE id = %s", (request_id,))
            request_data = cursor.fetchone()
            cursor.close()
            conn.close()
            
            return AdoptionRequest(**request_data) if request_data else None
        except Error as e:
            print(f"Error getting adoption request: {e}")
            return None
    
    def add_adoption_request(self, request_data: Dict[str, Any]) -> bool:
        """Add a new adoption request"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            
            # Generate new ID
            cursor.execute("SELECT id FROM adoption_requests WHERE id LIKE 'adopt_%' ORDER BY id DESC LIMIT 1")
            result = cursor.fetchone()
            if result:
                last_id = int(result[0].split('_')[1])
                new_id = f"adopt_{last_id + 1:04d}"
            else:
                new_id = "adopt_0001"
            
            request_data['id'] = new_id
            
            cursor.execute("""
                INSERT INTO adoption_requests 
                (id, pet_id, user_id, full_name, email, phone, address, reason, status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                request_data['id'],
                request_data['pet_id'],
                request_data.get('user_id'),
                request_data['full_name'],
                request_data['email'],
                request_data['phone'],
                request_data['address'],
                request_data.get('reason', ''),
                request_data.get('status', 'pending')
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error adding adoption request: {e}")
            return False
    
    def update_adoption_request(self, request_id: str, request_data: Dict[str, Any]) -> bool:
        """Update an existing adoption request"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE adoption_requests 
                SET pet_id = %s, user_id = %s, full_name = %s, email = %s, 
                    phone = %s, address = %s, reason = %s, status = %s,
                    visit_date = %s, visit_time = %s, admin_notes = %s
                WHERE id = %s
            """, (
                request_data['pet_id'],
                request_data.get('user_id'),
                request_data['full_name'],
                request_data['email'],
                request_data['phone'],
                request_data['address'],
                request_data.get('reason', ''),
                request_data.get('status', 'pending'),
                request_data.get('visit_date'),
                request_data.get('visit_time', ''),
                request_data.get('admin_notes', ''),
                request_id
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error updating adoption request: {e}")
            return False
    
    def delete_adoption_request(self, request_id: str) -> bool:
        """Delete an adoption request"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("DELETE FROM adoption_requests WHERE id = %s", (request_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error deleting adoption request: {e}")
            return False
    
    # Booking CRUD operations
    def get_all_bookings(self) -> List[Booking]:
        """Get all bookings"""
        try:
            conn = self._get_connection()
            if not conn:
                return []
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM bookings ORDER BY created_at DESC")
            bookings_data = cursor.fetchall()
            cursor.close()
            conn.close()
            
            # Convert date to string
            for booking in bookings_data:
                if booking.get('date'):
                    booking['date'] = str(booking['date'])
            
            return [Booking(**booking) for booking in bookings_data]
        except Error as e:
            print(f"Error getting bookings: {e}")
            return []
    
    def get_booking_by_id(self, booking_id: str) -> Optional[Booking]:
        """Get booking by ID"""
        try:
            conn = self._get_connection()
            if not conn:
                return None
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM bookings WHERE id = %s", (booking_id,))
            booking_data = cursor.fetchone()
            cursor.close()
            conn.close()
            
            if booking_data and booking_data.get('date'):
                booking_data['date'] = str(booking_data['date'])
            
            return Booking(**booking_data) if booking_data else None
        except Error as e:
            print(f"Error getting booking: {e}")
            return None
    
    def add_booking(self, booking_data: Dict[str, Any]) -> bool:
        """Add a new booking"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            
            # Generate new ID if not provided
            if 'id' not in booking_data or not booking_data['id']:
                cursor.execute("SELECT id FROM bookings WHERE id LIKE 'book_%' ORDER BY id DESC LIMIT 1")
                result = cursor.fetchone()
                if result:
                    last_id = int(result[0].split('_')[1])
                    new_id = f"book_{last_id + 1:04d}"
                else:
                    new_id = "book_0001"
                booking_data['id'] = new_id
            
            cursor.execute("""
                INSERT INTO bookings 
                (id, service_id, user_id, date, time_slot, pet_name, owner_name, owner_email, owner_phone, status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                booking_data['id'],
                booking_data['service_id'],
                booking_data.get('user_id'),
                booking_data['date'],
                booking_data['time_slot'],
                booking_data.get('pet_name'),
                booking_data.get('owner_name'),
                booking_data.get('owner_email'),
                booking_data.get('owner_phone'),
                booking_data.get('status', 'confirmed')
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error adding booking: {e}")
            return False
    
    def update_booking(self, booking_id: str, booking_data: Dict[str, Any]) -> bool:
        """Update an existing booking"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE bookings 
                SET service_id = %s, user_id = %s, date = %s, time_slot = %s, 
                    pet_name = %s, owner_name = %s, owner_email = %s, owner_phone = %s, status = %s
                WHERE id = %s
            """, (
                booking_data['service_id'],
                booking_data.get('user_id'),
                booking_data['date'],
                booking_data['time_slot'],
                booking_data.get('pet_name'),
                booking_data.get('owner_name'),
                booking_data.get('owner_email'),
                booking_data.get('owner_phone'),
                booking_data.get('status', 'confirmed'),
                booking_id
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error updating booking: {e}")
            return False
    
    def delete_booking(self, booking_id: str) -> bool:
        """Delete a booking"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("DELETE FROM bookings WHERE id = %s", (booking_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error deleting booking: {e}")
            return False
    
    # Notification CRUD operations
    def get_user_notifications(self, user_id: str, unread_only: bool = False) -> List:
        """Get notifications for a specific user"""
        try:
            conn = self._get_connection()
            if not conn:
                return []
            
            cursor = conn.cursor(dictionary=True)
            
            if unread_only:
                cursor.execute("""
                    SELECT * FROM notifications 
                    WHERE user_id = %s AND `read` = FALSE 
                    ORDER BY created_at DESC
                """, (user_id,))
            else:
                cursor.execute("""
                    SELECT * FROM notifications 
                    WHERE user_id = %s 
                    ORDER BY created_at DESC
                """, (user_id,))
            
            notifications_data = cursor.fetchall()
            cursor.close()
            conn.close()
            
            # Convert to Notification objects
            from models.types import Notification
            notifications = []
            for notif_data in notifications_data:
                if notif_data.get('created_at'):
                    notif_data['created_at'] = str(notif_data['created_at'])
                notif_data['read'] = bool(notif_data.get('read', False))
                notifications.append(Notification(**notif_data))
            
            return notifications
        except Error as e:
            print(f"Error getting notifications: {e}")
            return []
    
    def add_notification(self, notification_data: Dict[str, Any]) -> bool:
        """Add a new notification"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            
            # Generate new ID
            cursor.execute("SELECT id FROM notifications WHERE id LIKE 'notif_%' ORDER BY id DESC LIMIT 1")
            result = cursor.fetchone()
            if result:
                last_id = int(result[0].split('_')[1])
                new_id = f"notif_{last_id + 1:06d}"
            else:
                new_id = "notif_000001"
            
            notification_data['id'] = new_id
            
            cursor.execute("""
                INSERT INTO notifications (id, user_id, title, message, type, `read`, related_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                notification_data['id'],
                notification_data['user_id'],
                notification_data['title'],
                notification_data['message'],
                notification_data['type'],
                notification_data.get('read', False),
                notification_data.get('related_id', '')
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error adding notification: {e}")
            return False
    
    def mark_notification_read(self, notification_id: str) -> bool:
        """Mark a notification as read"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("UPDATE notifications SET `read` = TRUE WHERE id = %s", (notification_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error marking notification as read: {e}")
            return False
    
    def mark_all_notifications_read(self, user_id: str) -> bool:
        """Mark all notifications as read for a user"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("UPDATE notifications SET `read` = TRUE WHERE user_id = %s", (user_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error marking all notifications as read: {e}")
            return False
    
    def delete_notification(self, notification_id: str) -> bool:
        """Delete a notification"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("DELETE FROM notifications WHERE id = %s", (notification_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error deleting notification: {e}")
            return False
    
    def get_unread_count(self, user_id: str) -> int:
        """Get count of unread notifications for a user"""
        try:
            conn = self._get_connection()
            if not conn:
                return 0
            
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM notifications WHERE user_id = %s AND `read` = FALSE", (user_id,))
            count = cursor.fetchone()[0]
            cursor.close()
            conn.close()
            return count
        except Error as e:
            print(f"Error getting unread count: {e}")
            return 0
    
    # User CRUD operations
    def get_all_users(self) -> List:
        """Get all users"""
        try:
            conn = self._get_connection()
            if not conn:
                return []
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users ORDER BY created_at DESC")
            users_data = cursor.fetchall()
            cursor.close()
            conn.close()
            
            # Convert to User objects
            from models.types import User
            users = []
            for user_data in users_data:
                user_data.pop('created_at', None)
                user_data.pop('is_current', None)  # Remove database-only field
                users.append(User(**user_data))
            
            return users
        except Error as e:
            print(f"Error getting users: {e}")
            return []
    
    def get_user_by_id(self, user_id: str):
        """Get user by ID"""
        try:
            conn = self._get_connection()
            if not conn:
                return None
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
            user_data = cursor.fetchone()
            cursor.close()
            conn.close()
            
            if user_data:
                from models.types import User
                user_data.pop('created_at', None)
                user_data.pop('is_current', None)  # Remove database-only field
                return User(**user_data)
            return None
        except Error as e:
            print(f"Error getting user: {e}")
            return None
    
    def get_user_by_email(self, email: str):
        """Get user by email"""
        try:
            conn = self._get_connection()
            if not conn:
                return None
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
            user_data = cursor.fetchone()
            cursor.close()
            conn.close()
            
            if user_data:
                from models.types import User
                user_data.pop('created_at', None)
                user_data.pop('is_current', None)  # Remove database-only field
                return User(**user_data)
            return None
        except Error as e:
            print(f"Error getting user by email: {e}")
            return None
    
    def get_current_user(self):
        """Get current logged in user"""
        try:
            conn = self._get_connection()
            if not conn:
                return None
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE is_current = TRUE LIMIT 1")
            user_data = cursor.fetchone()
            cursor.close()
            conn.close()
            
            if user_data:
                from models.types import User
                user_data.pop('created_at', None)
                user_data.pop('is_current', None)  # Remove database-only field
                return User(**user_data)
            return None
        except Error as e:
            print(f"Error getting current user: {e}")
            return None
    
    def add_user(self, user_data: Dict[str, Any]) -> bool:
        """Add a new user"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            
            # Generate new ID if not provided
            if 'id' not in user_data or not user_data['id']:
                from datetime import datetime
                user_data['id'] = str(int(datetime.now().timestamp()))
            
            cursor.execute("""
                INSERT INTO users (id, email, username, password, profile_picture, is_admin, is_current)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                user_data['id'],
                user_data['email'],
                user_data['username'],
                user_data.get('password', ''),
                user_data.get('profile_picture', 'assets/default_profile.png'),
                user_data.get('is_admin', False),
                user_data.get('is_current', False)
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error adding user: {e}")
            return False
    
    def update_user(self, user_id: str, user_data: Dict[str, Any]) -> bool:
        """Update an existing user"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE users 
                SET email = %s, username = %s, password = %s, profile_picture = %s, 
                    is_admin = %s, is_current = %s
                WHERE id = %s
            """, (
                user_data['email'],
                user_data['username'],
                user_data.get('password', ''),
                user_data.get('profile_picture', 'assets/default_profile.png'),
                user_data.get('is_admin', False),
                user_data.get('is_current', False),
                user_id
            ))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error updating user: {e}")
            return False
    
    def set_current_user(self, user_id: str) -> bool:
        """Set a user as the current logged in user"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            
            # First, set all users as not current
            cursor.execute("UPDATE users SET is_current = FALSE")
            
            # Then set the specified user as current
            cursor.execute("UPDATE users SET is_current = TRUE WHERE id = %s", (user_id,))
            
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error setting current user: {e}")
            return False
    
    def clear_current_user(self) -> bool:
        """Clear current user (logout)"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("UPDATE users SET is_current = FALSE")
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error clearing current user: {e}")
            return False
    
    def delete_user(self, user_id: str) -> bool:
        """Delete a user"""
        try:
            conn = self._get_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error deleting user: {e}")
            return False

# Global MySQL data manager instance
mysql_data_manager = MySQLDataManager()
