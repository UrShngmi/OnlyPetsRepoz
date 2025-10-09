"""
Data Manager for CRUD operations - MySQL wrapper
Uses MySQL (XAMPP) database exclusively
"""
from typing import List, Optional, Dict, Any
from models.types import Pet, Service, Product, AdoptionRequest, Booking
from data.mysql_data_manager import mysql_data_manager as _mysql_manager

class DataManager:
    """
    Data Manager - MySQL wrapper for all CRUD operations
    Requires MySQL (XAMPP) to be running
    """
    def __init__(self):
        if not _mysql_manager:
            raise RuntimeError("MySQL database is required. Please ensure XAMPP MySQL is running.")
    
    # Pet CRUD operations
    def get_all_pets(self) -> List[Pet]:
        """Get all pets"""
        return _mysql_manager.get_all_pets()
    
    def get_pet_by_id(self, pet_id: str) -> Optional[Pet]:
        """Get pet by ID"""
        return _mysql_manager.get_pet_by_id(pet_id)
    
    def add_pet(self, pet_data: Dict[str, Any]) -> bool:
        """Add a new pet"""
        return _mysql_manager.add_pet(pet_data)
    
    def update_pet(self, pet_id: str, pet_data: Dict[str, Any]) -> bool:
        """Update an existing pet"""
        return _mysql_manager.update_pet(pet_id, pet_data)
    
    def delete_pet(self, pet_id: str) -> bool:
        """Delete a pet"""
        return _mysql_manager.delete_pet(pet_id)
    
    # Service CRUD operations
    def get_all_services(self) -> List[Service]:
        """Get all services"""
        return _mysql_manager.get_all_services()
    
    def get_service_by_id(self, service_id: str) -> Optional[Service]:
        """Get service by ID"""
        return _mysql_manager.get_service_by_id(service_id)
    
    def add_service(self, service_data: Dict[str, Any]) -> bool:
        """Add a new service"""
        return _mysql_manager.add_service(service_data)
    
    def update_service(self, service_id: str, service_data: Dict[str, Any]) -> bool:
        """Update an existing service"""
        return _mysql_manager.update_service(service_id, service_data)
    
    def delete_service(self, service_id: str) -> bool:
        """Delete a service"""
        return _mysql_manager.delete_service(service_id)
    
    # Product CRUD operations
    def get_all_products(self) -> List[Product]:
        """Get all products"""
        return _mysql_manager.get_all_products()
    
    def get_product_by_id(self, product_id: str) -> Optional[Product]:
        """Get product by ID"""
        return _mysql_manager.get_product_by_id(product_id)
    
    def add_product(self, product_data: Dict[str, Any]) -> bool:
        """Add a new product"""
        return _mysql_manager.add_product(product_data)
    
    def update_product(self, product_id: str, product_data: Dict[str, Any]) -> bool:
        """Update an existing product"""
        return _mysql_manager.update_product(product_id, product_data)
    
    def delete_product(self, product_id: str) -> bool:
        """Delete a product"""
        return _mysql_manager.delete_product(product_id)
    
    # Adoption Request CRUD operations
    def get_all_adoption_requests(self) -> List[AdoptionRequest]:
        """Get all adoption requests"""
        return _mysql_manager.get_all_adoption_requests()
    
    def get_adoption_request_by_id(self, request_id: str) -> Optional[AdoptionRequest]:
        """Get adoption request by ID"""
        return _mysql_manager.get_adoption_request_by_id(request_id)
    
    def add_adoption_request(self, request_data: Dict[str, Any]) -> bool:
        """Add a new adoption request"""
        return _mysql_manager.add_adoption_request(request_data)
    
    def update_adoption_request(self, request_id: str, request_data: Dict[str, Any]) -> bool:
        """Update an existing adoption request"""
        return _mysql_manager.update_adoption_request(request_id, request_data)
    
    def delete_adoption_request(self, request_id: str) -> bool:
        """Delete an adoption request"""
        return _mysql_manager.delete_adoption_request(request_id)
    
    # Booking CRUD operations
    def get_all_bookings(self) -> List[Booking]:
        """Get all bookings"""
        return _mysql_manager.get_all_bookings()
    
    def get_booking_by_id(self, booking_id: str) -> Optional[Booking]:
        """Get booking by ID"""
        return _mysql_manager.get_booking_by_id(booking_id)
    
    def add_booking(self, booking_data: Dict[str, Any]) -> bool:
        """Add a new booking"""
        return _mysql_manager.add_booking(booking_data)
    
    def update_booking(self, booking_id: str, booking_data: Dict[str, Any]) -> bool:
        """Update an existing booking"""
        return _mysql_manager.update_booking(booking_id, booking_data)
    
    def delete_booking(self, booking_id: str) -> bool:
        """Delete a booking"""
        return _mysql_manager.delete_booking(booking_id)
    
    # Notification operations
    def get_user_notifications(self, user_id: str, unread_only: bool = False) -> List:
        """Get notifications for a user"""
        return _mysql_manager.get_user_notifications(user_id, unread_only)
    
    def add_notification(self, notification_data: Dict[str, Any]) -> bool:
        """Add a notification"""
        return _mysql_manager.add_notification(notification_data)
    
    def mark_notification_read(self, notification_id: str) -> bool:
        """Mark notification as read"""
        return _mysql_manager.mark_notification_read(notification_id)
    
    def mark_all_notifications_read(self, user_id: str) -> bool:
        """Mark all notifications as read"""
        return _mysql_manager.mark_all_notifications_read(user_id)
    
    def delete_notification(self, notification_id: str) -> bool:
        """Delete a notification"""
        return _mysql_manager.delete_notification(notification_id)
    
    def get_unread_count(self, user_id: str) -> int:
        """Get unread notification count"""
        return _mysql_manager.get_unread_count(user_id)
    
    # User operations
    def get_all_users(self) -> List:
        """Get all users"""
        return _mysql_manager.get_all_users()
    
    def get_user_by_id(self, user_id: str):
        """Get user by ID"""
        return _mysql_manager.get_user_by_id(user_id)
    
    def get_user_by_email(self, email: str):
        """Get user by email"""
        return _mysql_manager.get_user_by_email(email)
    
    def get_current_user(self):
        """Get current logged in user"""
        return _mysql_manager.get_current_user()
    
    def add_user(self, user_data: Dict[str, Any]) -> bool:
        """Add a new user"""
        return _mysql_manager.add_user(user_data)
    
    def update_user(self, user_id: str, user_data: Dict[str, Any]) -> bool:
        """Update an existing user"""
        return _mysql_manager.update_user(user_id, user_data)
    
    def set_current_user(self, user_id: str) -> bool:
        """Set a user as the current logged in user"""
        return _mysql_manager.set_current_user(user_id)
    
    def clear_current_user(self) -> bool:
        """Clear current user (logout)"""
        return _mysql_manager.clear_current_user()
    
    def delete_user(self, user_id: str) -> bool:
        """Delete a user"""
        return _mysql_manager.delete_user(user_id)

# Global data manager instance
data_manager = DataManager()
