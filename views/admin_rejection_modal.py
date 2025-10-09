"""
Admin Adoption Rejection Modal
"""
import customtkinter as ctk
from tkinter import messagebox
from utils.colors import *
from models.data_manager import data_manager
from models.app_state import app_state
from utils.email_sender import email_sender

class AdoptionRejectionModal(ctk.CTkToplevel):
    def __init__(self, parent, request_data, on_complete):
        super().__init__(parent)
        
        self.request_data = request_data
        self.on_complete = on_complete
        
        # Configure window
        self.title("Reject Adoption Request")
        self.geometry("550x500")
        self.configure(fg_color=BG_PRIMARY)
        
        # Center window
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (550 // 2)
        y = (self.winfo_screenheight() // 2) - (500 // 2)
        self.geometry(f"+{x}+{y}")
        
        # Make modal
        self.transient(parent)
        self.grab_set()
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create modal widgets"""
        # Main container
        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=30, pady=30)
        
        # Title
        title = ctk.CTkLabel(
            main_frame,
            text="Reject Adoption Request",
            font=("Arial", 24, "bold"),
            text_color=ERROR_RED
        )
        title.pack(pady=(0, 20))
        
        # Request info
        info_frame = ctk.CTkFrame(main_frame, fg_color=BG_SECONDARY, corner_radius=10)
        info_frame.pack(fill="x", pady=(0, 20))
        
        info_content = ctk.CTkFrame(info_frame, fg_color="transparent")
        info_content.pack(fill="both", padx=20, pady=15)
        
        # Get pet name
        pet = data_manager.get_pet_by_id(self.request_data.pet_id)
        pet_name = pet.name if pet else "Unknown Pet"
        
        ctk.CTkLabel(
            info_content,
            text=f"Pet: {pet_name}",
            font=("Arial", 14, "bold"),
            text_color=TEXT_PRIMARY,
            anchor="w"
        ).pack(anchor="w", pady=2)
        
        ctk.CTkLabel(
            info_content,
            text=f"Applicant: {self.request_data.full_name}",
            font=("Arial", 12),
            text_color=TEXT_SECONDARY,
            anchor="w"
        ).pack(anchor="w", pady=2)
        
        ctk.CTkLabel(
            info_content,
            text=f"Email: {self.request_data.email}",
            font=("Arial", 12),
            text_color=TEXT_SECONDARY,
            anchor="w"
        ).pack(anchor="w", pady=2)
        
        # Reason for rejection
        reason_label = ctk.CTkLabel(
            main_frame,
            text="Reason for Rejection (Optional)",
            font=("Arial", 12, "bold"),
            text_color=TEXT_PRIMARY,
            anchor="w"
        )
        reason_label.pack(anchor="w", pady=(10, 5))
        
        self.reason_text = ctk.CTkTextbox(
            main_frame,
            fg_color=BG_SECONDARY,
            border_color=BORDER_GRAY,
            text_color=TEXT_PRIMARY,
            height=150
        )
        self.reason_text.pack(fill="both", expand=True, pady=(0, 20))
        self.reason_text.insert("1.0", "Thank you for your interest. Unfortunately, we are unable to approve your application at this time.")
        
        # Send Email Checkbox
        self.send_email_var = ctk.BooleanVar(value=True)
        email_check = ctk.CTkCheckBox(
            main_frame,
            text="Send rejection email to applicant",
            variable=self.send_email_var,
            fg_color=ERROR_RED,
            hover_color=ERROR_RED_HOVER,
            text_color=TEXT_PRIMARY,
            font=("Arial", 12)
        )
        email_check.pack(anchor="w", pady=10)
        
        # Buttons
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(fill="x")
        
        reject_btn = ctk.CTkButton(
            button_frame,
            text="✗ Reject Request",
            fg_color=ERROR_RED,
            hover_color=ERROR_RED_HOVER,
            corner_radius=8,
            height=45,
            font=("Arial", 14, "bold"),
            command=self._reject
        )
        reject_btn.pack(side="left", expand=True, padx=5)
        
        cancel_btn = ctk.CTkButton(
            button_frame,
            text="Cancel",
            fg_color=BORDER_GRAY,
            hover_color=BORDER_GRAY_LIGHT,
            corner_radius=8,
            height=45,
            font=("Arial", 14),
            command=self.destroy
        )
        cancel_btn.pack(side="left", expand=True, padx=5)
    
    def _reject(self):
        """Reject the adoption request"""
        reason = self.reason_text.get("1.0", "end-1c").strip()
        
        # Update adoption request
        updated_data = {
            "pet_id": self.request_data.pet_id,
            "user_id": self.request_data.user_id,
            "full_name": self.request_data.full_name,
            "email": self.request_data.email,
            "phone": self.request_data.phone,
            "address": self.request_data.address,
            "reason": self.request_data.reason,
            "status": "rejected",
            "visit_date": "",
            "visit_time": "",
            "admin_notes": reason
        }
        
        if data_manager.update_adoption_request(self.request_data.id, updated_data):
            # Get pet name for notification
            pet = data_manager.get_pet_by_id(self.request_data.pet_id)
            pet_name = pet.name if pet else "Pet"
            
            # Create notification for user
            if self.request_data.user_id:
                notification_data = {
                    "user_id": self.request_data.user_id,
                    "title": "Adoption Request Update",
                    "message": f"Your adoption request for {pet_name} has been reviewed. Please check your email for details.",
                    "type": "adoption_rejected",
                    "related_id": self.request_data.id
                }
                data_manager.add_notification(notification_data)
            
            # Send email if requested
            if self.send_email_var.get():
                email_sender.send_adoption_rejection(
                    self.request_data.email,
                    self.request_data.full_name,
                    pet_name,
                    reason
                )
            
            app_state.add_toast("Adoption request rejected", 'info')
            self.on_complete()
            self.destroy()
        else:
            messagebox.showerror("Error", "Failed to reject adoption request.")
