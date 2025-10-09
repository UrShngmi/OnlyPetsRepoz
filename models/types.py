"""
Data models for OnlyPets application
"""
from dataclasses import dataclass, field
from typing import List, Optional, Literal

@dataclass
class Pet:
    id: str
    name: str
    species: Literal['Dog', 'Cat', 'Bird', 'Other']
    breed: str
    age: int
    description: str
    quick_facts: List[str]
    image_urls: List[str]

@dataclass
class Service:
    id: str
    name: str
    description: str
    price: float
    image_url: str
    duration: int  # in minutes
    activities: List[str]
    notes: Optional[str] = None

@dataclass
class Product:
    id: str
    name: str
    price: float
    image: str
    description: str = ""
    category: str = ""
    stock: int = 0

@dataclass
class CartItem:
    id: str
    name: str
    price: float
    image: str
    quantity: int

@dataclass
class Booking:
    service_id: str
    date: str  # YYYY-MM-DD
    time_slot: Literal['morning', 'afternoon']
    id: str = ""
    user_id: str = ""
    pet_name: str = ""
    owner_name: str = ""
    owner_email: str = ""
    owner_phone: str = ""
    status: str = "confirmed"  # confirmed, cancelled, completed
    created_at: str = ""

@dataclass
class AdoptionRequest:
    id: str
    pet_id: str
    user_id: str
    full_name: str
    email: str
    phone: str
    address: str
    reason: str = ""
    status: str = "pending"  # pending, approved, rejected
    visit_date: str = ""  # Scheduled visit date (YYYY-MM-DD)
    visit_time: str = ""  # Scheduled visit time
    admin_notes: str = ""  # Admin notes/comments
    created_at: str = ""  # Timestamp

@dataclass
class User:
    id: str
    email: str
    username: str
    profile_picture: str  # path to image file
    password: str = ""  # In real app, this would be hashed
    is_admin: bool = False  # Admin access flag

ToastType = Literal['success', 'error', 'info']

@dataclass
class Toast:
    id: int
    message: str
    type: ToastType

@dataclass
class Notification:
    id: str
    user_id: str
    title: str
    message: str
    type: str  # adoption_approved, adoption_rejected, booking_confirmed, etc.
    read: bool = False
    created_at: str = ""
    related_id: str = ""  # ID of related adoption/booking
