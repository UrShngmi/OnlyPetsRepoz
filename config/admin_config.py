"""
Admin Configuration
Default admin user credentials for the OnlyPets application
"""

class AdminConfig:
    """Default admin user configuration"""
    
    # Default admin credentials
    ADMIN_ID = "admin001"
    ADMIN_EMAIL = "admin@onlypets.com"
    ADMIN_USERNAME = "Admin"
    ADMIN_PASSWORD = "admin123"
    ADMIN_PROFILE_PICTURE = "assets/default_profile.png"
    
    @classmethod
    def get_admin_data(cls):
        """Get admin user data as dictionary"""
        return {
            "id": cls.ADMIN_ID,
            "email": cls.ADMIN_EMAIL,
            "username": cls.ADMIN_USERNAME,
            "password": cls.ADMIN_PASSWORD,
            "profile_picture": cls.ADMIN_PROFILE_PICTURE,
            "is_admin": True,
            "is_current": False
        }
    
    @classmethod
    def print_credentials(cls):
        """Print admin credentials for reference"""
        print("=" * 50)
        print("DEFAULT ADMIN CREDENTIALS")
        print("=" * 50)
        print(f"Email: {cls.ADMIN_EMAIL}")
        print(f"Password: {cls.ADMIN_PASSWORD}")
        print("=" * 50)
