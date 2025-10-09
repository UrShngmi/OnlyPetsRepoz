"""
User Notifications Panel
"""
import customtkinter as ctk
from utils.colors import *
from models.data_manager import data_manager
from models.app_state import app_state

class NotificationsPanel(ctk.CTkToplevel):
    def __init__(self, parent, user_id):
        super().__init__(parent)
        
        self.user_id = user_id
        
        # Configure window
        self.title("Notifications")
        self.geometry("500x600")
        self.configure(fg_color=BG_PRIMARY)
        
        # Center window
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (500 // 2)
        y = (self.winfo_screenheight() // 2) - (600 // 2)
        self.geometry(f"+{x}+{y}")
        
        # Make modal
        self.transient(parent)
        
        self._create_widgets()
        self._load_notifications()
    
    def _create_widgets(self):
        """Create notification panel widgets"""
        # Header
        header_frame = ctk.CTkFrame(self, fg_color=BG_SECONDARY, corner_radius=0)
        header_frame.pack(fill="x", padx=0, pady=0)
        
        header_content = ctk.CTkFrame(header_frame, fg_color="transparent")
        header_content.pack(fill="x", padx=20, pady=15)
        
        title = ctk.CTkLabel(
            header_content,
            text="🔔 Notifications",
            font=("Arial", 20, "bold"),
            text_color=TEXT_PRIMARY
        )
        title.pack(side="left")
        
        # Mark all as read button
        mark_all_btn = ctk.CTkButton(
            header_content,
            text="Mark All Read",
            fg_color="transparent",
            hover_color=HOVER_GRAY,
            text_color=PRIMARY_BLUE,
            border_width=1,
            border_color=PRIMARY_BLUE,
            corner_radius=8,
            width=120,
            height=35,
            command=self._mark_all_read
        )
        mark_all_btn.pack(side="right")
        
        # Scrollable notifications list
        self.notif_scroll = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color=BORDER_GRAY,
            scrollbar_button_hover_color=BORDER_GRAY_LIGHT
        )
        self.notif_scroll.pack(fill="both", expand=True, padx=20, pady=20)
    
    def _load_notifications(self):
        """Load and display notifications"""
        # Clear existing
        for widget in self.notif_scroll.winfo_children():
            widget.destroy()
        
        # Get notifications
        notifications = data_manager.get_user_notifications(self.user_id)
        
        if not notifications:
            # Show empty state
            empty_label = ctk.CTkLabel(
                self.notif_scroll,
                text="📭\n\nNo notifications yet",
                font=("Arial", 16),
                text_color=TEXT_SECONDARY,
                justify="center"
            )
            empty_label.pack(expand=True, pady=100)
            return
        
        # Display notifications
        for notif in notifications:
            notif_frame = ctk.CTkFrame(
                self.notif_scroll,
                fg_color=BG_SECONDARY if notif.read else BG_PRIMARY,
                corner_radius=10,
                border_width=2 if not notif.read else 0,
                border_color=PRIMARY_BLUE if not notif.read else "transparent"
            )
            notif_frame.pack(fill="x", pady=5)
            
            content_frame = ctk.CTkFrame(notif_frame, fg_color="transparent")
            content_frame.pack(fill="both", padx=15, pady=15)
            
            # Icon based on type
            icon_map = {
                "adoption_approved": "✅",
                "adoption_rejected": "❌",
                "booking_confirmed": "📅",
                "booking_cancelled": "🚫"
            }
            icon = icon_map.get(notif.type, "📢")
            
            # Title with icon
            title_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
            title_frame.pack(fill="x", pady=(0, 5))
            
            title_label = ctk.CTkLabel(
                title_frame,
                text=f"{icon} {notif.title}",
                font=("Arial", 14, "bold"),
                text_color=TEXT_PRIMARY,
                anchor="w"
            )
            title_label.pack(side="left", fill="x", expand=True)
            
            # Unread indicator
            if not notif.read:
                unread_badge = ctk.CTkLabel(
                    title_frame,
                    text="NEW",
                    font=("Arial", 10, "bold"),
                    fg_color=PRIMARY_BLUE,
                    text_color="white",
                    corner_radius=4,
                    width=40,
                    height=20
                )
                unread_badge.pack(side="right")
            
            # Message
            message_label = ctk.CTkLabel(
                content_frame,
                text=notif.message,
                font=("Arial", 12),
                text_color=TEXT_SECONDARY,
                anchor="w",
                wraplength=420,
                justify="left"
            )
            message_label.pack(anchor="w", pady=(0, 5))
            
            # Timestamp
            time_label = ctk.CTkLabel(
                content_frame,
                text=f"🕒 {notif.created_at}",
                font=("Arial", 10),
                text_color=TEXT_GRAY_300,
                anchor="w"
            )
            time_label.pack(anchor="w")
            
            # Action buttons
            action_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
            action_frame.pack(fill="x", pady=(10, 0))
            
            if not notif.read:
                mark_read_btn = ctk.CTkButton(
                    action_frame,
                    text="Mark as Read",
                    fg_color="transparent",
                    hover_color=HOVER_GRAY,
                    text_color=PRIMARY_BLUE,
                    border_width=1,
                    border_color=PRIMARY_BLUE,
                    corner_radius=6,
                    width=120,
                    height=30,
                    command=lambda n=notif: self._mark_read(n.id)
                )
                mark_read_btn.pack(side="left", padx=(0, 5))
            
            delete_btn = ctk.CTkButton(
                action_frame,
                text="Delete",
                fg_color="transparent",
                hover_color=HOVER_GRAY,
                text_color=ERROR_RED,
                border_width=1,
                border_color=ERROR_RED,
                corner_radius=6,
                width=80,
                height=30,
                command=lambda n=notif: self._delete_notification(n.id)
            )
            delete_btn.pack(side="left")
    
    def _mark_read(self, notification_id):
        """Mark notification as read"""
        if data_manager.mark_notification_read(notification_id):
            self._load_notifications()
            app_state.notify_change()  # Update badge count
    
    def _mark_all_read(self):
        """Mark all notifications as read"""
        if data_manager.mark_all_notifications_read(self.user_id):
            self._load_notifications()
            app_state.notify_change()  # Update badge count
    
    def _delete_notification(self, notification_id):
        """Delete a notification"""
        if data_manager.delete_notification(notification_id):
            self._load_notifications()
            app_state.notify_change()  # Update badge count
