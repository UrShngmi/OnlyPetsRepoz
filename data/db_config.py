"""
Database Configuration for MySQL (XAMPP)
"""
import mysql.connector
from mysql.connector import Error
import os

class DatabaseConfig:
    """MySQL Database Configuration"""
    
    # Default XAMPP MySQL settings
    HOST = 'localhost'
    PORT = 3306
    USER = 'root'
    PASSWORD = ''  # Default XAMPP has no password
    DATABASE = 'onlypets_db'
    
    @staticmethod
    def get_connection():
        """Get database connection"""
        try:
            connection = mysql.connector.connect(
                host=DatabaseConfig.HOST,
                port=DatabaseConfig.PORT,
                user=DatabaseConfig.USER,
                password=DatabaseConfig.PASSWORD,
                database=DatabaseConfig.DATABASE,
                autocommit=True
            )
            return connection
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            return None
    
    @staticmethod
    def initialize_database():
        """Initialize database and create tables if they don't exist"""
        try:
            # First connect without database to create it
            connection = mysql.connector.connect(
                host=DatabaseConfig.HOST,
                port=DatabaseConfig.PORT,
                user=DatabaseConfig.USER,
                password=DatabaseConfig.PASSWORD
            )
            cursor = connection.cursor()
            
            # Create database if not exists
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DatabaseConfig.DATABASE}")
            cursor.execute(f"USE {DatabaseConfig.DATABASE}")
            
            # Create pets table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS pets (
                    id VARCHAR(50) PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    species VARCHAR(50) NOT NULL,
                    breed VARCHAR(100) NOT NULL,
                    age INT NOT NULL,
                    description TEXT,
                    quick_facts JSON,
                    image_urls JSON,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create services table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS services (
                    id VARCHAR(50) PRIMARY KEY,
                    name VARCHAR(200) NOT NULL,
                    description TEXT,
                    price DECIMAL(10, 2) NOT NULL,
                    duration INT NOT NULL,
                    activities JSON,
                    image_url VARCHAR(500),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create products table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id VARCHAR(50) PRIMARY KEY,
                    name VARCHAR(200) NOT NULL,
                    description TEXT,
                    price DECIMAL(10, 2) NOT NULL,
                    category VARCHAR(100),
                    stock INT DEFAULT 0,
                    image VARCHAR(500),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create users table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id VARCHAR(50) PRIMARY KEY,
                    email VARCHAR(200) UNIQUE NOT NULL,
                    username VARCHAR(100) NOT NULL,
                    password VARCHAR(255) NOT NULL,
                    profile_picture VARCHAR(500),
                    is_admin BOOLEAN DEFAULT FALSE,
                    is_current BOOLEAN DEFAULT FALSE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create adoption_requests table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS adoption_requests (
                    id VARCHAR(50) PRIMARY KEY,
                    pet_id VARCHAR(50) NOT NULL,
                    user_id VARCHAR(50),
                    full_name VARCHAR(200) NOT NULL,
                    email VARCHAR(200) NOT NULL,
                    phone VARCHAR(50) NOT NULL,
                    address TEXT NOT NULL,
                    reason TEXT,
                    status VARCHAR(50) DEFAULT 'pending',
                    visit_date DATE NULL,
                    visit_time VARCHAR(50),
                    admin_notes TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (pet_id) REFERENCES pets(id) ON DELETE CASCADE
                )
            """)
            
            # Create bookings table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS bookings (
                    id VARCHAR(50) PRIMARY KEY,
                    service_id VARCHAR(50) NOT NULL,
                    user_id VARCHAR(50),
                    date DATE NOT NULL,
                    time_slot VARCHAR(50) NOT NULL,
                    pet_name VARCHAR(100),
                    owner_name VARCHAR(200),
                    owner_email VARCHAR(200),
                    owner_phone VARCHAR(50),
                    status VARCHAR(50) DEFAULT 'confirmed',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (service_id) REFERENCES services(id) ON DELETE CASCADE
                )
            """)
            
            # Create notifications table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS notifications (
                    id VARCHAR(50) PRIMARY KEY,
                    user_id VARCHAR(50) NOT NULL,
                    title VARCHAR(200) NOT NULL,
                    message TEXT NOT NULL,
                    type VARCHAR(50) NOT NULL,
                    `read` BOOLEAN DEFAULT FALSE,
                    related_id VARCHAR(50),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            """)
            
            connection.commit()
            cursor.close()
            connection.close()
            
            print("Database initialized successfully!")
            return True
            
        except Error as e:
            print(f"Error initializing database: {e}")
            return False

# Initialize database on module import
DatabaseConfig.initialize_database()
