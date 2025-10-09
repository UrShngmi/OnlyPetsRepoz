"""
Admin Adoption Approval Modal with Visit Scheduling
"""
import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime, timedelta
from utils.colors import *
from models.data_manager import data_manager
from models.app_state import app_state
from utils.email_sender import email_sender

class AdoptionApprovalModal(ctk.CTkToplevel):
    def __init__(self, parent, request_data, on_complete):
        super().__init__(parent)
        
        self.request_data = request_data
        self.on_complete = on_complete
        
        # Configure window
        self.title("Approve Adoption Request")
        self.geometry("600x700")
        self.configure(fg_color=BG_PRIMARY)
        
        # Center window
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (600 // 2)
        y = (self.winfo_screenheight() // 2) - (700 // 2)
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
            text="🎉 Approve Adoption Request",
            font=("Arial", 24, "bold"),
            text_color=SUCCESS_GREEN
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
        
        ctk.CTkLabel(
            info_content,
            text=f"Phone: {self.request_data.phone}",
            font=("Arial", 12),
            text_color=TEXT_SECONDARY,
            anchor="w"
        ).pack(anchor="w", pady=2)
        
        # Scrollable form
        form_scroll = ctk.CTkScrollableFrame(
            main_frame,
            fg_color="transparent",
            height=300
        )
        form_scroll.pack(fill="both", expand=True, pady=(0, 20))
        
        # Visit Date
        date_label = ctk.CTkLabel(
            form_scroll,
            text="Visit Date *",
            font=("Arial", 12, "bold"),
            text_color=TEXT_PRIMARY,
            anchor="w"
        )
        date_label.pack(anchor="w", pady=(10, 5))
        
        self.date_entry = ctk.CTkEntry(
            form_scroll,
            placeholder_text="YYYY-MM-DD (e.g., 2025-10-15)",
            fg_color=BG_SECONDARY,
            border_color=BORDER_GRAY,
            text_color=TEXT_PRIMARY,
            height=40
        )
        self.date_entry.pack(fill="x", pady=(0, 10))
        
        # Suggest tomorrow's date
        tomorrow = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        self.date_entry.insert(0, tomorrow)
        
        # Visit Time
        time_label = ctk.CTkLabel(
            form_scroll,
            text="Visit Time *",
            font=("Arial", 12, "bold"),
            text_color=TEXT_PRIMARY,
            anchor="w"
        )
        time_label.pack(anchor="w", pady=(10, 5))
        
        self.time_entry = ctk.CTkEntry(
            form_scroll,
            placeholder_text="e.g., 10:00 AM - 11:00 AM",
            fg_color=BG_SECONDARY,
            border_color=BORDER_GRAY,
            text_color=TEXT_PRIMARY,
            height=40
        )
        self.time_entry.pack(fill="x", pady=(0, 10))
        self.time_entry.insert(0, "10:00 AM - 11:00 AM")
        
        # Admin Notes
        notes_label = ctk.CTkLabel(
            form_scroll,
            text="Admin Notes (Optional)",
            font=("Arial", 12, "bold"),
            text_color=TEXT_PRIMARY,
            anchor="w"
        )
        notes_label.pack(anchor="w", pady=(10, 5))
        
        self.notes_text = ctk.CTkTextbox(
            form_scroll,
            fg_color=BG_SECONDARY,
            border_color=BORDER_GRAY,
            text_color=TEXT_PRIMARY,
            height=100
        )
        self.notes_text.pack(fill="x", pady=(0, 10))
        self.notes_text.insert("1.0", "Please bring your ID and any pet care questions you may have.")
        
        # Send Email Checkbox
        self.send_email_var = ctk.BooleanVar(value=True)
        email_check = ctk.CTkCheckBox(
            form_scroll,
            text="Send approval email to applicant",
            variable=self.send_email_var,
            fg_color=SUCCESS_GREEN,
            hover_color=SUCCESS_GREEN_HOVER,
            text_color=TEXT_PRIMARY,
            font=("Arial", 12)
        )
        email_check.pack(anchor="w", pady=10)
        
        # Buttons
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(fill="x")
        
        approve_btn = ctk.CTkButton(
            button_frame,
            text="✓ Approve & Schedule",
            fg_color=SUCCESS_GREEN,
            hover_color=SUCCESS_GREEN_HOVER,
            corner_radius=8,
            height=45,
            font=("Arial", 14, "bold"),
            command=self._approve
        )
        approve_btn.pack(side="left", expand=True, padx=5)
        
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
    
    def _approve(self):
        """Approve the adoption request"""
        try:
            visit_date = self.date_entry.get().strip()
            visit_time = self.time_entry.get().strip()
            admin_notes = self.notes_text.get("1.0", "end-1c").strip()
            
            # Validate
            if not visit_date or not visit_time:
                messagebox.showerror("Validation Error", "Please enter both visit date and time.")
                return
            
            # Validate date format
            try:
                datetime.strptime(visit_date, '%Y-%m-%d')
            except ValueError:
                messagebox.showerror("Invalid Date", "Please enter date in YYYY-MM-DD format.")
                return
            
            # Update adoption request
            updated_data = {
                "pet_id": self.request_data.pet_id,
                "user_id": self.request_data.user_id,
                "full_name": self.request_data.full_name,
                "email": self.request_data.email,
                "phone": self.request_data.phone,
                "address": self.request_data.address,
                "reason": self.request_data.reason,
                "status": "approved",
                "visit_date": visit_date,
                "visit_time": visit_time,
                "admin_notes": admin_notes
            }
            
            if data_manager.update_adoption_request(self.request_data.id, updated_data):
                # Get pet name for notification
                pet = data_manager.get_pet_by_id(self.request_data.pet_id)
                pet_name = pet.name if pet else "Pet"
                
                # Create notification for user
                if self.request_data.user_id:
                    notification_data = {
                        "user_id": self.request_data.user_id,
                        "title": "Adoption Request Approved!",
                        "message": f"Your adoption request for {pet_name} has been approved! Visit scheduled for {visit_date} at {visit_time}.",
                        "type": "adoption_approved",
                        "related_id": self.request_data.id
                    }
                    data_manager.add_notification(notification_data)
                
                # Send email if requested
                if self.send_email_var.get():
                    email_sender.send_adoption_approval(
                        self.request_data.email,
                        self.request_data.full_name,
                        pet_name,
                        visit_date,
                        visit_time,
                        admin_notes
                    )
                
                app_state.add_toast("Adoption request approved and scheduled!", 'success')
                self.on_complete()
                self.destroy()
            else:
                messagebox.showerror("Error", "Failed to approve adoption request.")
        
        except Exception as e:
            print(f"Error in adoption approval: {e}")
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            # Still close the modal even if there's an error
            self.destroy()
