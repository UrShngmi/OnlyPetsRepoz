"""
Admin Dashboard Page - Manage pets, services, and products
"""
import customtkinter as ctk
from tkinter import filedialog, messagebox
from utils.colors import *
from models.data_manager import data_manager
from models.app_state import app_state
from views.admin_adoption_modal import AdoptionApprovalModal
from views.admin_rejection_modal import AdoptionRejectionModal
import os

class AdminPage(ctk.CTkFrame):
    def __init__(self, parent, app):
        super().__init__(parent, fg_color="transparent")
        self.app = app
        self.current_tab = "pets"
        self.selected_item = None
        self.edit_mode = False
        
        # Sorting state
        self.adoption_sort_by = "date"  # date, status, name
        self.adoption_sort_order = "desc"  # asc, desc
        self.booking_sort_by = "date"  # date, status, service
        self.booking_sort_order = "desc"  # asc, desc
        
        self._create_widgets()
        self._update_list_header()
        self._load_pets_data()
    
    def refresh_data(self):
        """Refresh current tab data - called when admin page becomes active"""
        if self.current_tab == "pets":
            self._load_pets_data()
        elif self.current_tab == "services":
            self._load_services_data()
        elif self.current_tab == "products":
            self._load_products_data()
        elif self.current_tab == "adoptions":
            self._load_adoptions_data()
        elif self.current_tab == "bookings":
            self._load_bookings_data()
    
    def _create_widgets(self):
        """Create admin dashboard UI"""
        # Title
        title_frame = ctk.CTkFrame(self, fg_color="transparent")
        title_frame.pack(fill="x", pady=(0, 20))
        
        title = ctk.CTkLabel(
            title_frame,
            text="Admin Dashboard",
            font=("Arial", 32, "bold"),
            text_color=TEXT_PRIMARY
        )
        title.pack(side="left")
        
        # Tab Navigation
        self.tab_frame = ctk.CTkFrame(self, fg_color=BG_SECONDARY, corner_radius=10)
        self.tab_frame.pack(fill="x", pady=(0, 20))
        
        tabs = [
            ("Pets", "pets"),
            ("Services", "services"),
            ("Products", "products"),
            ("Adoption Requests", "adoptions"),
            ("Service Bookings", "bookings")
        ]
        
        self.tab_buttons = {}
        for tab_name, tab_id in tabs:
            btn = ctk.CTkButton(
                self.tab_frame,
                text=tab_name,
                fg_color=PRIMARY_BLUE if self.current_tab == tab_id else "transparent",
                hover_color=PRIMARY_BLUE_HOVER,
                corner_radius=8,
                height=40,
                command=lambda t=tab_id: self._switch_tab(t)
            )
            btn.pack(side="left", padx=5, pady=5)
            self.tab_buttons[tab_id] = btn
        
        # Content Area - Use grid for better space management
        self.content_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.content_frame.pack(fill="both", expand=True)
        
        # Configure grid weights for proper expansion
        self.content_frame.grid_columnconfigure(0, weight=2, minsize=350)  # List panel - 40% width
        self.content_frame.grid_columnconfigure(1, weight=3, minsize=500)  # Form panel - 60% width
        self.content_frame.grid_rowconfigure(0, weight=1)
        
        # Main Panel - Will be used for full-width display for adoptions/bookings
        self.main_panel = ctk.CTkFrame(self.content_frame, fg_color=BG_SECONDARY, corner_radius=10)
        
        # Left Panel - List
        self.list_frame = ctk.CTkFrame(self.content_frame, fg_color=BG_SECONDARY, corner_radius=10)
        self.list_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        # List Header
        self.list_header = ctk.CTkFrame(self.list_frame, fg_color="transparent")
        self.list_header.pack(fill="x", padx=15, pady=15)
        
        self.list_title = ctk.CTkLabel(
            self.list_header,
            text="Items",
            font=("Arial", 18, "bold"),
            text_color=TEXT_PRIMARY
        )
        self.list_title.pack(side="left")
        
        # Add button (will be shown/hidden dynamically)
        self.add_btn = ctk.CTkButton(
            self.list_header,
            text="+ Add New",
            fg_color=SUCCESS_GREEN,
            hover_color=SUCCESS_GREEN_HOVER,
            corner_radius=8,
            width=100,
            height=35,
            command=self._add_new_item
        )
        # Initially hidden, will be shown for appropriate tabs
        self.add_btn.pack_forget()
        
        # Scrollable List
        self.list_scroll = ctk.CTkScrollableFrame(
            self.list_frame,
            fg_color="transparent",
            scrollbar_button_color=BORDER_GRAY,
            scrollbar_button_hover_color=BORDER_GRAY_LIGHT
        )
        self.list_scroll.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        # Right Panel - Form
        self.form_frame = ctk.CTkFrame(self.content_frame, fg_color=BG_SECONDARY, corner_radius=10)
        self.form_frame.grid(row=0, column=1, sticky="nsew")
        
        # Form Header
        form_header = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        form_header.pack(fill="x", padx=20, pady=20)
        
        self.form_title = ctk.CTkLabel(
            form_header,
            text="Item Details",
            font=("Arial", 18, "bold"),
            text_color=TEXT_PRIMARY
        )
        self.form_title.pack(side="left")
        
        # Form Content (scrollable)
        self.form_scroll = ctk.CTkScrollableFrame(
            self.form_frame,
            fg_color="transparent",
            scrollbar_button_color=BORDER_GRAY,
            scrollbar_button_hover_color=BORDER_GRAY_LIGHT
        )
        self.form_scroll.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Main Panel Header (for full-width tabs)
        self.main_header = ctk.CTkFrame(self.main_panel, fg_color="transparent")
        self.main_header.pack(fill="x", padx=20, pady=20)
        
        self.main_title = ctk.CTkLabel(
            self.main_header,
            text="Items",
            font=("Arial", 18, "bold"),
            text_color=TEXT_PRIMARY
        )
        self.main_title.pack(side="left")
        
        # Main Panel Content (scrollable)
        self.main_scroll = ctk.CTkScrollableFrame(
            self.main_panel,
            fg_color="transparent",
            scrollbar_button_color=BORDER_GRAY,
            scrollbar_button_hover_color=BORDER_GRAY_LIGHT
        )
        self.main_scroll.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Form fields will be dynamically created based on tab
        self.form_fields = {}
    
    def _switch_tab(self, tab_id):
        """Switch between tabs"""
        self.current_tab = tab_id
        self.selected_item = None
        self.edit_mode = False
        
        # Update tab button colors
        for btn_id, btn in self.tab_buttons.items():
            if btn_id == tab_id:
                btn.configure(fg_color=PRIMARY_BLUE)
            else:
                btn.configure(fg_color="transparent")
        
        # Update list header title and add button visibility
        self._update_list_header()
        
        # Reload data
        if tab_id == "pets":
            self._load_pets_data()
        elif tab_id == "services":
            self._load_services_data()
        elif tab_id == "products":
            self._load_products_data()
        elif tab_id == "adoptions":
            self._load_adoptions_data()
        elif tab_id == "bookings":
            self._load_bookings_data()
    
    def _load_pets_data(self):
        """Load pets into list"""
        # Clear list
        for widget in self.list_scroll.winfo_children():
            widget.destroy()
        
        # Load pets
        pets = data_manager.get_all_pets()
        
        for pet in pets:
            item_frame = ctk.CTkFrame(
                self.list_scroll,
                fg_color=BG_PRIMARY,
                corner_radius=8,
                height=80
            )
            item_frame.pack(fill="x", pady=5)
            item_frame.pack_propagate(False)
            
            # Pet info
            info_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True, padx=15, pady=10)
            
            name_label = ctk.CTkLabel(
                info_frame,
                text=pet.name,
                font=("Arial", 14, "bold"),
                text_color=TEXT_PRIMARY,
                anchor="w"
            )
            name_label.pack(anchor="w")
            
            details_label = ctk.CTkLabel(
                info_frame,
                text=f"{pet.species} • {pet.breed} • {pet.age} years",
                font=("Arial", 11),
                text_color=TEXT_SECONDARY,
                anchor="w"
            )
            details_label.pack(anchor="w")
            
            # Action buttons
            action_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            action_frame.pack(side="right", padx=10)
            
            edit_btn = ctk.CTkButton(
                action_frame,
                text="Edit",
                fg_color=PRIMARY_BLUE,
                hover_color=PRIMARY_BLUE_HOVER,
                corner_radius=6,
                width=60,
                height=30,
                command=lambda p=pet: self._edit_pet(p)
            )
            edit_btn.pack(side="left", padx=2)
            
            delete_btn = ctk.CTkButton(
                action_frame,
                text="Delete",
                fg_color=ERROR_RED,
                hover_color=ERROR_RED_HOVER,
                corner_radius=6,
                width=60,
                height=30,
                command=lambda p=pet: self._delete_pet(p.id)
            )
            delete_btn.pack(side="left", padx=2)
        
        # Show empty form
        self._show_pet_form()
    
    def _load_services_data(self):
        """Load services into list"""
        # Clear list
        for widget in self.list_scroll.winfo_children():
            widget.destroy()
        
        # Load services
        services = data_manager.get_all_services()
        
        for service in services:
            item_frame = ctk.CTkFrame(
                self.list_scroll,
                fg_color=BG_PRIMARY,
                corner_radius=8,
                height=80
            )
            item_frame.pack(fill="x", pady=5)
            item_frame.pack_propagate(False)
            
            # Service info
            info_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True, padx=15, pady=10)
            
            name_label = ctk.CTkLabel(
                info_frame,
                text=service.name,
                font=("Arial", 14, "bold"),
                text_color=TEXT_PRIMARY,
                anchor="w"
            )
            name_label.pack(anchor="w")
            
            details_label = ctk.CTkLabel(
                info_frame,
                text=f"₱{service.price:,.2f} • {service.duration} min",
                font=("Arial", 11),
                text_color=TEXT_SECONDARY,
                anchor="w"
            )
            details_label.pack(anchor="w")
            
            # Action buttons
            action_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            action_frame.pack(side="right", padx=10)
            
            edit_btn = ctk.CTkButton(
                action_frame,
                text="Edit",
                fg_color=PRIMARY_BLUE,
                hover_color=PRIMARY_BLUE_HOVER,
                corner_radius=6,
                width=60,
                height=30,
                command=lambda s=service: self._edit_service(s)
            )
            edit_btn.pack(side="left", padx=2)
            
            delete_btn = ctk.CTkButton(
                action_frame,
                text="Delete",
                fg_color=ERROR_RED,
                hover_color=ERROR_RED_HOVER,
                corner_radius=6,
                width=60,
                height=30,
                command=lambda s=service: self._delete_service(s.id)
            )
            delete_btn.pack(side="left", padx=2)
        
        # Show empty form
        self._show_service_form()
    
    def _load_products_data(self):
        """Load products into list"""
        # Clear list
        for widget in self.list_scroll.winfo_children():
            widget.destroy()
        
        # Load products
        products = data_manager.get_all_products()
        
        for product in products:
            item_frame = ctk.CTkFrame(
                self.list_scroll,
                fg_color=BG_PRIMARY,
                corner_radius=8,
                height=80
            )
            item_frame.pack(fill="x", pady=5)
            item_frame.pack_propagate(False)
            
            # Product info
            info_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True, padx=15, pady=10)
            
            name_label = ctk.CTkLabel(
                info_frame,
                text=product.name,
                font=("Arial", 14, "bold"),
                text_color=TEXT_PRIMARY,
                anchor="w"
            )
            name_label.pack(anchor="w")
            
            details_label = ctk.CTkLabel(
                info_frame,
                text=f"₱{product.price:,.2f} • Stock: {product.stock}",
                font=("Arial", 11),
                text_color=TEXT_SECONDARY,
                anchor="w"
            )
            details_label.pack(anchor="w")
            
            # Action buttons
            action_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            action_frame.pack(side="right", padx=10)
            
            edit_btn = ctk.CTkButton(
                action_frame,
                text="Edit",
                fg_color=PRIMARY_BLUE,
                hover_color=PRIMARY_BLUE_HOVER,
                corner_radius=6,
                width=60,
                height=30,
                command=lambda p=product: self._edit_product(p)
            )
            edit_btn.pack(side="left", padx=2)
            
            delete_btn = ctk.CTkButton(
                action_frame,
                text="Delete",
                fg_color=ERROR_RED,
                hover_color=ERROR_RED_HOVER,
                corner_radius=6,
                width=60,
                height=30,
                command=lambda p=product: self._delete_product(p.id)
            )
            delete_btn.pack(side="left", padx=2)
        
        # Show empty form
        self._show_product_form()
    
    def _load_adoptions_data(self):
        """Load adoption requests into list"""
        # Clear main scroll (full-width display)
        for widget in self.main_scroll.winfo_children():
            widget.destroy()
        
        # Add sorting controls
        sort_frame = ctk.CTkFrame(self.main_scroll, fg_color=BG_SECONDARY, corner_radius=8)
        sort_frame.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(
            sort_frame,
            text="Sort by:",
            font=("Arial", 11, "bold"),
            text_color=TEXT_SECONDARY
        ).pack(side="left", padx=(10, 5))
        
        # Sort buttons with enhanced indicators
        sort_options = [
            ("📅 Date", "date"),
            ("🏷️ Status", "status"),
            ("👤 Name", "name")
        ]
        
        for label, sort_key in sort_options:
            is_active = self.adoption_sort_by == sort_key
            
            # Create descriptive sort indicator
            if is_active:
                if sort_key == "date":
                    indicator = " ⬇️ Newest First" if self.adoption_sort_order == "desc" else " ⬆️ Oldest First"
                elif sort_key == "status":
                    # Status sorting: approved, pending, rejected, etc.
                    indicator = " ⬇️ Z→A" if self.adoption_sort_order == "desc" else " ⬆️ A→Z"
                elif sort_key == "name":
                    # Name sorting: A-Z means ascending (asc), Z-A means descending (desc)
                    indicator = " ⬇️ Z→A" if self.adoption_sort_order == "desc" else " ⬆️ A→Z"
            else:
                indicator = ""
            
            btn = ctk.CTkButton(
                sort_frame,
                text=f"{label}{indicator}",
                fg_color=PRIMARY_BLUE if is_active else "transparent",
                hover_color=PRIMARY_BLUE_HOVER,
                corner_radius=6,
                width=150 if is_active else 100,
                height=30,
                command=lambda k=sort_key: self._sort_adoptions(k)
            )
            btn.pack(side="left", padx=2)
        
        # Load adoption requests
        requests = data_manager.get_all_adoption_requests()
        
        # Sort requests
        if self.adoption_sort_by == "date":
            requests.sort(key=lambda r: r.created_at or "", reverse=(self.adoption_sort_order == "desc"))
        elif self.adoption_sort_by == "status":
            requests.sort(key=lambda r: r.status, reverse=(self.adoption_sort_order == "desc"))
        elif self.adoption_sort_by == "name":
            requests.sort(key=lambda r: r.full_name, reverse=(self.adoption_sort_order == "desc"))
        
        for request in requests:
            item_frame = ctk.CTkFrame(
                self.main_scroll,
                fg_color=BG_PRIMARY,
                corner_radius=8,
                height=100
            )
            item_frame.pack(fill="x", pady=5)
            item_frame.pack_propagate(False)
            
            # Request info
            info_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True, padx=15, pady=10)
            
            # Get pet name
            pet = data_manager.get_pet_by_id(request.pet_id)
            pet_name = pet.name if pet else "Unknown Pet"
            
            name_label = ctk.CTkLabel(
                info_frame,
                text=f"🐾 {pet_name} - {request.full_name}",
                font=("Arial", 14, "bold"),
                text_color=TEXT_PRIMARY,
                anchor="w"
            )
            name_label.pack(anchor="w")
            
            details_label = ctk.CTkLabel(
                info_frame,
                text=f"📧 {request.email} • 📞 {request.phone}",
                font=("Arial", 11),
                text_color=TEXT_SECONDARY,
                anchor="w"
            )
            details_label.pack(anchor="w")
            
            # Show visit schedule if approved
            if request.status == "approved" and request.visit_date:
                visit_label = ctk.CTkLabel(
                    info_frame,
                    text=f"📅 Visit: {request.visit_date} at {request.visit_time}",
                    font=("Arial", 11),
                    text_color=SUCCESS_GREEN,
                    anchor="w"
                )
                visit_label.pack(anchor="w")
            
            status_color = SUCCESS_GREEN if request.status == "approved" else (ERROR_RED if request.status == "rejected" else YELLOW_PRIMARY)
            status_label = ctk.CTkLabel(
                info_frame,
                text=f"Status: {request.status.upper()}",
                font=("Arial", 11, "bold"),
                text_color=status_color,
                anchor="w"
            )
            status_label.pack(anchor="w")
            
            # Action buttons
            action_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            action_frame.pack(side="right", padx=10)
            
            if request.status == "pending":
                approve_btn = ctk.CTkButton(
                    action_frame,
                    text="Approve",
                    fg_color=SUCCESS_GREEN,
                    hover_color=SUCCESS_GREEN_HOVER,
                    corner_radius=6,
                    width=70,
                    height=30,
                    command=lambda r=request: self._approve_adoption(r.id)
                )
                approve_btn.pack(side="left", padx=2)
                
                reject_btn = ctk.CTkButton(
                    action_frame,
                    text="Reject",
                    fg_color=ERROR_RED,
                    hover_color=ERROR_RED_HOVER,
                    corner_radius=6,
                    width=70,
                    height=30,
                    command=lambda r=request: self._reject_adoption(r.id)
                )
                reject_btn.pack(side="left", padx=2)
            
            delete_btn = ctk.CTkButton(
                action_frame,
                text="Delete",
                fg_color=BORDER_GRAY,
                hover_color=BORDER_GRAY_LIGHT,
                corner_radius=6,
                width=60,
                height=30,
                command=lambda r=request: self._delete_adoption(r.id)
            )
            delete_btn.pack(side="left", padx=2)
        
        # Add info message at the bottom if no requests
        if not requests:
            info_label = ctk.CTkLabel(
                self.main_scroll,
                text="No adoption requests found.\n\nRequests will appear here when users submit adoption applications.",
                font=("Arial", 14),
                text_color=TEXT_SECONDARY,
                justify="center"
            )
            info_label.pack(expand=True, pady=50)
    
    def _load_bookings_data(self):
        """Load service bookings into list"""
        # Clear main scroll (full-width display)
        for widget in self.main_scroll.winfo_children():
            widget.destroy()
        
        # Add sorting controls
        sort_frame = ctk.CTkFrame(self.main_scroll, fg_color=BG_SECONDARY, corner_radius=8)
        sort_frame.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(
            sort_frame,
            text="Sort by:",
            font=("Arial", 11, "bold"),
            text_color=TEXT_SECONDARY
        ).pack(side="left", padx=(10, 5))
        
        # Sort buttons with enhanced indicators
        sort_options = [
            ("📅 Date", "date"),
            ("🏷️ Status", "status"),
            ("💼 Service", "service")
        ]
        
        for label, sort_key in sort_options:
            is_active = self.booking_sort_by == sort_key
            
            # Create descriptive sort indicator
            if is_active:
                if sort_key == "date":
                    indicator = " ⬇️ Newest First" if self.booking_sort_order == "desc" else " ⬆️ Oldest First"
                elif sort_key == "status":
                    # Status sorting: confirmed, completed, cancelled, etc.
                    indicator = " ⬇️ Z→A" if self.booking_sort_order == "desc" else " ⬆️ A→Z"
                elif sort_key == "service":
                    # Service name sorting: A-Z means ascending (asc), Z-A means descending (desc)
                    indicator = " ⬇️ Z→A" if self.booking_sort_order == "desc" else " ⬆️ A→Z"
            else:
                indicator = ""
            
            btn = ctk.CTkButton(
                sort_frame,
                text=f"{label}{indicator}",
                fg_color=PRIMARY_BLUE if is_active else "transparent",
                hover_color=PRIMARY_BLUE_HOVER,
                corner_radius=6,
                width=160 if is_active else 110,
                height=30,
                command=lambda k=sort_key: self._sort_bookings(k)
            )
            btn.pack(side="left", padx=2)
        
        # Load bookings
        bookings = data_manager.get_all_bookings()
        
        # Sort bookings
        if self.booking_sort_by == "date":
            bookings.sort(key=lambda b: b.date or "", reverse=(self.booking_sort_order == "desc"))
        elif self.booking_sort_by == "status":
            bookings.sort(key=lambda b: b.status, reverse=(self.booking_sort_order == "desc"))
        elif self.booking_sort_by == "service":
            bookings.sort(key=lambda b: b.service_id, reverse=(self.booking_sort_order == "desc"))
        
        for booking in bookings:
            item_frame = ctk.CTkFrame(
                self.main_scroll,
                fg_color=BG_PRIMARY,
                corner_radius=8,
                height=100
            )
            item_frame.pack(fill="x", pady=5)
            item_frame.pack_propagate(False)
            
            # Booking info
            info_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True, padx=15, pady=10)
            
            # Get service name
            service = data_manager.get_service_by_id(booking.service_id)
            service_name = service.name if service else "Unknown Service"
            
            name_label = ctk.CTkLabel(
                info_frame,
                text=f"💼 {service_name}",
                font=("Arial", 14, "bold"),
                text_color=TEXT_PRIMARY,
                anchor="w"
            )
            name_label.pack(anchor="w")
            
            # Service booking date and time (prominently displayed under service name)
            booking_date_label = ctk.CTkLabel(
                info_frame,
                text=f"📅 Scheduled: {booking.date} at {booking.time_slot.capitalize()}",
                font=("Arial", 12, "bold"),
                text_color=YELLOW_PRIMARY,
                anchor="w"
            )
            booking_date_label.pack(anchor="w", pady=(2, 5))
            
            customer_label = ctk.CTkLabel(
                info_frame,
                text=f"👤 {booking.owner_name} • 📧 {booking.owner_email}",
                font=("Arial", 11),
                text_color=TEXT_SECONDARY,
                anchor="w"
            )
            customer_label.pack(anchor="w")
            
            if booking.pet_name:
                pet_label = ctk.CTkLabel(
                    info_frame,
                    text=f"🐾 Pet: {booking.pet_name}",
                    font=("Arial", 11),
                    text_color=TEXT_SECONDARY,
                    anchor="w"
                )
                pet_label.pack(anchor="w")
            
            status_color = SUCCESS_GREEN if booking.status == "completed" else (ERROR_RED if booking.status == "cancelled" else PRIMARY_BLUE)
            status_label = ctk.CTkLabel(
                info_frame,
                text=f"Status: {booking.status.upper()}",
                font=("Arial", 11, "bold"),
                text_color=status_color,
                anchor="w"
            )
            status_label.pack(anchor="w")
            
            # Action buttons
            action_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            action_frame.pack(side="right", padx=10)
            
            if booking.status == "confirmed":
                complete_btn = ctk.CTkButton(
                    action_frame,
                    text="Complete",
                    fg_color=SUCCESS_GREEN,
                    hover_color=SUCCESS_GREEN_HOVER,
                    corner_radius=6,
                    width=80,
                    height=30,
                    command=lambda b=booking: self._complete_booking(b.id)
                )
                complete_btn.pack(side="left", padx=2)
                
                cancel_btn = ctk.CTkButton(
                    action_frame,
                    text="Cancel",
                    fg_color=ERROR_RED,
                    hover_color=ERROR_RED_HOVER,
                    corner_radius=6,
                    width=70,
                    height=30,
                    command=lambda b=booking: self._cancel_booking(b.id)
                )
                cancel_btn.pack(side="left", padx=2)
            
            delete_btn = ctk.CTkButton(
                action_frame,
                text="Delete",
                fg_color=BORDER_GRAY,
                hover_color=BORDER_GRAY_LIGHT,
                corner_radius=6,
                width=60,
                height=30,
                command=lambda b=booking: self._delete_booking_record(b.id)
            )
            delete_btn.pack(side="left", padx=2)
        
        # Add info message at the bottom if no bookings
        if not bookings:
            info_label = ctk.CTkLabel(
                self.main_scroll,
                text="No service bookings found.\n\nBookings will appear here when users schedule services.",
                font=("Arial", 14),
                text_color=TEXT_SECONDARY,
                justify="center"
            )
            info_label.pack(expand=True, pady=50)
    
    def _show_pet_form(self, pet=None):
        """Show pet form"""
        # Clear form
        for widget in self.form_scroll.winfo_children():
            widget.destroy()
        self.form_fields.clear()
        
        # Update title
        self.form_title.configure(text="Add New Pet" if not pet else f"Edit Pet: {pet.name}")
        
        # Form fields
        fields = [
            ("Name", "name", "entry", pet.name if pet else ""),
            ("Species", "species", "dropdown", pet.species if pet else "Dog"),
            ("Breed", "breed", "entry", pet.breed if pet else ""),
            ("Age", "age", "entry", str(pet.age) if pet else ""),
            ("Description", "description", "textbox", pet.description if pet else ""),
            ("Quick Facts", "quick_facts", "textbox", "\n".join(pet.quick_facts) if pet else ""),
            ("Image URLs", "image_urls", "textbox", "\n".join(pet.image_urls) if pet else "")
        ]
        
        for label_text, field_name, field_type, default_value in fields:
            field_frame = ctk.CTkFrame(self.form_scroll, fg_color="transparent")
            field_frame.pack(fill="x", pady=10)
            
            label = ctk.CTkLabel(
                field_frame,
                text=label_text,
                font=("Arial", 12, "bold"),
                text_color=TEXT_PRIMARY,
                anchor="w"
            )
            label.pack(anchor="w", pady=(0, 5))
            
            if field_type == "entry":
                widget = ctk.CTkEntry(
                    field_frame,
                    fg_color=BG_PRIMARY,
                    border_color=BORDER_GRAY,
                    text_color=TEXT_PRIMARY,
                    height=40
                )
                widget.insert(0, default_value)
            elif field_type == "dropdown":
                widget = ctk.CTkOptionMenu(
                    field_frame,
                    values=["Dog", "Cat", "Bird", "Other"],
                    fg_color=BG_PRIMARY,
                    button_color=PRIMARY_BLUE,
                    button_hover_color=PRIMARY_BLUE_HOVER,
                    height=40
                )
                widget.set(default_value)
            elif field_type == "textbox":
                widget = ctk.CTkTextbox(
                    field_frame,
                    fg_color=BG_PRIMARY,
                    border_color=BORDER_GRAY,
                    text_color=TEXT_PRIMARY,
                    height=100
                )
                widget.insert("1.0", default_value)
            
            widget.pack(fill="x")
            self.form_fields[field_name] = widget
        
        # Action buttons
        button_frame = ctk.CTkFrame(self.form_scroll, fg_color="transparent")
        button_frame.pack(fill="x", pady=20)
        
        save_btn = ctk.CTkButton(
            button_frame,
            text="Save Pet",
            fg_color=SUCCESS_GREEN,
            hover_color=SUCCESS_GREEN_HOVER,
            corner_radius=8,
            height=45,
            command=lambda: self._save_pet(pet.id if pet else None)
        )
        save_btn.pack(side="left", expand=True, padx=5)
        
        cancel_btn = ctk.CTkButton(
            button_frame,
            text="Cancel",
            fg_color=BORDER_GRAY,
            hover_color=BORDER_GRAY_LIGHT,
            corner_radius=8,
            height=45,
            command=self._cancel_edit
        )
        cancel_btn.pack(side="left", expand=True, padx=5)
    
    def _show_service_form(self, service=None):
        """Show service form"""
        # Clear form
        for widget in self.form_scroll.winfo_children():
            widget.destroy()
        self.form_fields.clear()
        
        # Update title
        self.form_title.configure(text="Add New Service" if not service else f"Edit Service: {service.name}")
        
        # Form fields
        fields = [
            ("Name", "name", "entry", service.name if service else ""),
            ("Description", "description", "textbox", service.description if service else ""),
            ("Price (₱)", "price", "entry", str(service.price) if service else ""),
            ("Duration (minutes)", "duration", "entry", str(service.duration) if service else ""),
            ("Activities", "activities", "textbox", "\n".join(service.activities) if service else ""),
            ("Image URL", "image_url", "entry", service.image_url if service else "")
        ]
        
        for label_text, field_name, field_type, default_value in fields:
            field_frame = ctk.CTkFrame(self.form_scroll, fg_color="transparent")
            field_frame.pack(fill="x", pady=10)
            
            label = ctk.CTkLabel(
                field_frame,
                text=label_text,
                font=("Arial", 12, "bold"),
                text_color=TEXT_PRIMARY,
                anchor="w"
            )
            label.pack(anchor="w", pady=(0, 5))
            
            if field_type == "entry":
                widget = ctk.CTkEntry(
                    field_frame,
                    fg_color=BG_PRIMARY,
                    border_color=BORDER_GRAY,
                    text_color=TEXT_PRIMARY,
                    height=40
                )
                widget.insert(0, default_value)
            elif field_type == "textbox":
                widget = ctk.CTkTextbox(
                    field_frame,
                    fg_color=BG_PRIMARY,
                    border_color=BORDER_GRAY,
                    text_color=TEXT_PRIMARY,
                    height=100
                )
                widget.insert("1.0", default_value)
            
            widget.pack(fill="x")
            self.form_fields[field_name] = widget
        
        # Action buttons
        button_frame = ctk.CTkFrame(self.form_scroll, fg_color="transparent")
        button_frame.pack(fill="x", pady=20)
        
        save_btn = ctk.CTkButton(
            button_frame,
            text="Save Service",
            fg_color=SUCCESS_GREEN,
            hover_color=SUCCESS_GREEN_HOVER,
            corner_radius=8,
            height=45,
            command=lambda: self._save_service(service.id if service else None)
        )
        save_btn.pack(side="left", expand=True, padx=5)
        
        cancel_btn = ctk.CTkButton(
            button_frame,
            text="Cancel",
            fg_color=BORDER_GRAY,
            hover_color=BORDER_GRAY_LIGHT,
            corner_radius=8,
            height=45,
            command=self._cancel_edit
        )
        cancel_btn.pack(side="left", expand=True, padx=5)
    
    def _show_product_form(self, product=None):
        """Show product form"""
        # Clear form
        for widget in self.form_scroll.winfo_children():
            widget.destroy()
        self.form_fields.clear()
        
        # Update title
        self.form_title.configure(text="Add New Product" if not product else f"Edit Product: {product.name}")
        
        # Form fields
        fields = [
            ("Name", "name", "entry", product.name if product else ""),
            ("Description", "description", "textbox", product.description if product else ""),
            ("Price (₱)", "price", "entry", str(product.price) if product else ""),
            ("Category", "category", "entry", product.category if product else ""),
            ("Stock", "stock", "entry", str(product.stock) if product else ""),
            ("Image URL", "image", "entry", product.image if product else "")
        ]
        
        for label_text, field_name, field_type, default_value in fields:
            field_frame = ctk.CTkFrame(self.form_scroll, fg_color="transparent")
            field_frame.pack(fill="x", pady=10)
            
            label = ctk.CTkLabel(
                field_frame,
                text=label_text,
                font=("Arial", 12, "bold"),
                text_color=TEXT_PRIMARY,
                anchor="w"
            )
            label.pack(anchor="w", pady=(0, 5))
            
            if field_type == "entry":
                widget = ctk.CTkEntry(
                    field_frame,
                    fg_color=BG_PRIMARY,
                    border_color=BORDER_GRAY,
                    text_color=TEXT_PRIMARY,
                    height=40
                )
                widget.insert(0, default_value)
            elif field_type == "textbox":
                widget = ctk.CTkTextbox(
                    field_frame,
                    fg_color=BG_PRIMARY,
                    border_color=BORDER_GRAY,
                    text_color=TEXT_PRIMARY,
                    height=100
                )
                widget.insert("1.0", default_value)
            
            widget.pack(fill="x")
            self.form_fields[field_name] = widget
        
        # Action buttons
        button_frame = ctk.CTkFrame(self.form_scroll, fg_color="transparent")
        button_frame.pack(fill="x", pady=20)
        
        save_btn = ctk.CTkButton(
            button_frame,
            text="Save Product",
            fg_color=SUCCESS_GREEN,
            hover_color=SUCCESS_GREEN_HOVER,
            corner_radius=8,
            height=45,
            command=lambda: self._save_product(product.id if product else None)
        )
        save_btn.pack(side="left", expand=True, padx=5)
        
        cancel_btn = ctk.CTkButton(
            button_frame,
            text="Cancel",
            fg_color=BORDER_GRAY,
            hover_color=BORDER_GRAY_LIGHT,
            corner_radius=8,
            height=45,
            command=self._cancel_edit
        )
        cancel_btn.pack(side="left", expand=True, padx=5)
    
    def _add_new_item(self):
        """Add new item based on current tab"""
        if self.current_tab == "pets":
            self._show_pet_form()
        elif self.current_tab == "services":
            self._show_service_form()
        elif self.current_tab == "products":
            self._show_product_form()
    
    def _edit_pet(self, pet):
        """Edit pet"""
        self.selected_item = pet
        self.edit_mode = True
        self._show_pet_form(pet)
    
    def _edit_service(self, service):
        """Edit service"""
        self.selected_item = service
        self.edit_mode = True
        self._show_service_form(service)
    
    def _edit_product(self, product):
        """Edit product"""
        self.selected_item = product
        self.edit_mode = True
        self._show_product_form(product)
    
    def _save_pet(self, pet_id=None):
        """Save pet data"""
        try:
            # Get form data
            pet_data = {
                "name": self.form_fields["name"].get(),
                "species": self.form_fields["species"].get(),
                "breed": self.form_fields["breed"].get(),
                "age": int(self.form_fields["age"].get()),
                "description": self.form_fields["description"].get("1.0", "end-1c"),
                "quick_facts": [f.strip() for f in self.form_fields["quick_facts"].get("1.0", "end-1c").split("\n") if f.strip()],
                "image_urls": [u.strip() for u in self.form_fields["image_urls"].get("1.0", "end-1c").split("\n") if u.strip()]
            }
            
            # Save
            if pet_id:
                success = data_manager.update_pet(pet_id, pet_data)
                message = "Pet updated successfully!"
            else:
                success = data_manager.add_pet(pet_data)
                message = "Pet added successfully!"
            
            if success:
                app_state.add_toast(message, 'success')
                self._load_pets_data()
                # Reload app state pets
                app_state.pets = data_manager.get_all_pets()
                app_state.notify_change()
            else:
                app_state.add_toast("Failed to save pet", 'error')
        except Exception as e:
            app_state.add_toast(f"Error: {str(e)}", 'error')
    
    def _save_service(self, service_id=None):
        """Save service data"""
        try:
            # Get form data
            service_data = {
                "name": self.form_fields["name"].get(),
                "description": self.form_fields["description"].get("1.0", "end-1c"),
                "price": float(self.form_fields["price"].get()),
                "duration": int(self.form_fields["duration"].get()),
                "activities": [a.strip() for a in self.form_fields["activities"].get("1.0", "end-1c").split("\n") if a.strip()],
                "image_url": self.form_fields["image_url"].get()
            }
            
            # Save
            if service_id:
                success = data_manager.update_service(service_id, service_data)
                message = "Service updated successfully!"
            else:
                success = data_manager.add_service(service_data)
                message = "Service added successfully!"
            
            if success:
                app_state.add_toast(message, 'success')
                self._load_services_data()
                # Reload app state services
                app_state.services = data_manager.get_all_services()
                app_state.notify_change()
            else:
                app_state.add_toast("Failed to save service", 'error')
        except Exception as e:
            app_state.add_toast(f"Error: {str(e)}", 'error')
    
    def _save_product(self, product_id=None):
        """Save product data"""
        try:
            # Get form data
            product_data = {
                "name": self.form_fields["name"].get(),
                "description": self.form_fields["description"].get("1.0", "end-1c"),
                "price": float(self.form_fields["price"].get()),
                "category": self.form_fields["category"].get(),
                "stock": int(self.form_fields["stock"].get()),
                "image": self.form_fields["image"].get()
            }
            
            # Save
            if product_id:
                success = data_manager.update_product(product_id, product_data)
                message = "Product updated successfully!"
            else:
                success = data_manager.add_product(product_data)
                message = "Product added successfully!"
            
            if success:
                app_state.add_toast(message, 'success')
                self._load_products_data()
            else:
                app_state.add_toast("Failed to save product", 'error')
        except Exception as e:
            app_state.add_toast(f"Error: {str(e)}", 'error')
    
    def _delete_pet(self, pet_id):
        """Delete pet"""
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this pet?"):
            if data_manager.delete_pet(pet_id):
                app_state.add_toast("Pet deleted successfully!", 'success')
                self._load_pets_data()
                # Reload app state pets
                app_state.pets = data_manager.get_all_pets()
                app_state.notify_change()
            else:
                app_state.add_toast("Failed to delete pet", 'error')
    
    def _delete_service(self, service_id):
        """Delete service"""
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this service?"):
            if data_manager.delete_service(service_id):
                app_state.add_toast("Service deleted successfully!", 'success')
                self._load_services_data()
                # Reload app state services
                app_state.services = data_manager.get_all_services()
                app_state.notify_change()
            else:
                app_state.add_toast("Failed to delete service", 'error')
    
    def _delete_product(self, product_id):
        """Delete product"""
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this product?"):
            if data_manager.delete_product(product_id):
                app_state.add_toast("Product deleted successfully!", 'success')
                self._load_products_data()
            else:
                app_state.add_toast("Failed to delete product", 'error')
    
    def _cancel_edit(self):
        """Cancel editing"""
        self.selected_item = None
        self.edit_mode = False
        
        if self.current_tab == "pets":
            self._show_pet_form()
        elif self.current_tab == "services":
            self._show_service_form()
        elif self.current_tab == "products":
            self._show_product_form()
    
    # Adoption request actions
    def _approve_adoption(self, request_id):
        """Approve adoption request with scheduling"""
        request_data = data_manager.get_adoption_request_by_id(request_id)
        if request_data:
            AdoptionApprovalModal(self, request_data, self._load_adoptions_data)
    
    def _reject_adoption(self, request_id):
        """Reject adoption request with reason"""
        request_data = data_manager.get_adoption_request_by_id(request_id)
        if request_data:
            AdoptionRejectionModal(self, request_data, self._load_adoptions_data)
    
    def _delete_adoption(self, request_id):
        """Delete adoption request"""
        if messagebox.askyesno("Confirm Delete", "Delete this adoption request?"):
            if data_manager.delete_adoption_request(request_id):
                app_state.add_toast("Adoption request deleted", 'success')
                self._load_adoptions_data()
            else:
                app_state.add_toast("Failed to delete request", 'error')
    
    def _sort_adoptions(self, sort_key):
        """Sort adoption requests"""
        if self.adoption_sort_by == sort_key:
            # Toggle order
            self.adoption_sort_order = "asc" if self.adoption_sort_order == "desc" else "desc"
        else:
            self.adoption_sort_by = sort_key
            self.adoption_sort_order = "desc"
        self._load_adoptions_data()
    
    # Booking actions
    def _complete_booking(self, booking_id):
        """Mark booking as completed"""
        if messagebox.askyesno("Confirm Completion", "Mark this booking as completed?"):
            booking_data = data_manager.get_booking_by_id(booking_id)
            if booking_data:
                updated_data = {
                    "service_id": booking_data.service_id,
                    "date": booking_data.date,
                    "time_slot": booking_data.time_slot,
                    "user_id": booking_data.user_id,
                    "pet_name": booking_data.pet_name,
                    "owner_name": booking_data.owner_name,
                    "owner_email": booking_data.owner_email,
                    "owner_phone": booking_data.owner_phone,
                    "status": "completed"
                }
                if data_manager.update_booking(booking_id, updated_data):
                    app_state.add_toast("Booking marked as completed!", 'success')
                    self._load_bookings_data()
                else:
                    app_state.add_toast("Failed to update booking", 'error')
    
    def _cancel_booking(self, booking_id):
        """Cancel booking"""
        if messagebox.askyesno("Confirm Cancellation", "Cancel this booking?"):
            booking_data = data_manager.get_booking_by_id(booking_id)
            if booking_data:
                updated_data = {
                    "service_id": booking_data.service_id,
                    "date": booking_data.date,
                    "time_slot": booking_data.time_slot,
                    "user_id": booking_data.user_id,
                    "pet_name": booking_data.pet_name,
                    "owner_name": booking_data.owner_name,
                    "owner_email": booking_data.owner_email,
                    "owner_phone": booking_data.owner_phone,
                    "status": "cancelled"
                }
                if data_manager.update_booking(booking_id, updated_data):
                    app_state.add_toast("Booking cancelled", 'info')
                    self._load_bookings_data()
                else:
                    app_state.add_toast("Failed to cancel booking", 'error')
    
    def _delete_booking_record(self, booking_id):
        """Delete booking record"""
        if messagebox.askyesno("Confirm Delete", "Delete this booking record?"):
            if data_manager.delete_booking(booking_id):
                app_state.add_toast("Booking deleted", 'success')
                self._load_bookings_data()
            else:
                app_state.add_toast("Failed to delete booking", 'error')
    
    def _sort_bookings(self, sort_key):
        """Sort bookings"""
        if self.booking_sort_by == sort_key:
            # Toggle order
            self.booking_sort_order = "asc" if self.booking_sort_order == "desc" else "desc"
        else:
            self.booking_sort_by = sort_key
            self.booking_sort_order = "desc"
        self._load_bookings_data()
    
    def _update_list_header(self):
        """Update list header based on current tab"""
        tab_titles = {
            "pets": "Pets",
            "services": "Services", 
            "products": "Products",
            "adoptions": "Adoption Requests",
            "bookings": "Service Bookings"
        }
        
        # Show/hide panels based on tab type
        if self.current_tab in ["adoptions", "bookings"]:
            # Use full-width main panel for adoptions and bookings
            self.list_frame.grid_forget()
            self.form_frame.grid_forget()
            self.main_panel.grid(row=0, column=0, columnspan=2, sticky="nsew")
            
            # Update main panel title
            self.main_title.configure(text=tab_titles.get(self.current_tab, "Items"))
        else:
            # Use split layout for pets, services, products
            self.main_panel.grid_forget()
            self.list_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
            self.form_frame.grid(row=0, column=1, sticky="nsew")
            
            # Update list title
            self.list_title.configure(text=tab_titles.get(self.current_tab, "Items"))
            
            # Show/hide add button based on tab
            if self.current_tab in ["pets", "services", "products"]:
                self.add_btn.pack(side="right")
            else:
                self.add_btn.pack_forget()
    
    def add_notification(self, notification_data):
        """Helper method to add notification"""
        return data_manager.add_notification(notification_data)
