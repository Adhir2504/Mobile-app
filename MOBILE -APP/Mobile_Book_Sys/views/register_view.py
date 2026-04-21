"""
Register View
User registration screen
"""

import flet as ft
import asyncio
from api_service import api_service


class RegisterView:
    """Registration screen for new users"""
    
    def __init__(self, page: ft.Page, on_register_success):
        self.page = page
        self.on_register_success = on_register_success
        self.username_field = None
        self.email_field = None
        self.password_field = None
        self.confirm_password_field = None
        self.first_name_field = None
        self.last_name_field = None
        self.member_type_dropdown = None
        self.phone_field = None
        self.register_button = None
        self.error_text = None
        self.success_text = None
    
    def get_view(self) -> ft.View:
        """Return the register view"""
        return ft.View(
            route="/register",
            controls=[
                self._build_content()
            ],
            vertical_alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            padding=20,
            scroll=ft.ScrollMode.AUTO
        )
    
    def _build_content(self) -> ft.Column:
        """Build the registration form content"""
        # App title
        title = ft.Text(
            "Create Account",
            size=28,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.BLUE_700
        )
        
        subtitle = ft.Text(
            "Join our sports facility booking system",
            size=16,
            color=ft.Colors.GREY_600
        )
        
        # Username field
        self.username_field = ft.TextField(
            label="Username",
            hint_text="Choose a username",
            prefix_icon=ft.icons.Icons.PERSON,
            text_size=16,
            width=350
        )
        
        # Email field
        self.email_field = ft.TextField(
            label="Email",
            hint_text="Enter your email",
            prefix_icon=ft.icons.Icons.EMAIL,
            keyboard_type=ft.KeyboardType.EMAIL,
            text_size=16,
            width=350
        )
        
        # First name field
        self.first_name_field = ft.TextField(
            label="First Name",
            hint_text="Enter your first name",
            prefix_icon=ft.icons.Icons.BADGE,
            text_size=16,
            width=350
        )
        
        # Last name field
        self.last_name_field = ft.TextField(
            label="Last Name",
            hint_text="Enter your last name",
            prefix_icon=ft.icons.Icons.BADGE,
            text_size=16,
            width=350
        )
        
        # Member type dropdown
        self.member_type_dropdown = ft.Dropdown(
            label="Member Type",
            hint_text="Select your member type",
            width=350,
            options=[
                ft.dropdown.Option("student", "Student"),
                ft.dropdown.Option("staff", "Staff"),
                ft.dropdown.Option("admin", "Administrator")
            ]
        )
        
        # Phone field
        self.phone_field = ft.TextField(
            label="Phone (Optional)",
            hint_text="Enter your phone number",
            prefix_icon=ft.icons.Icons.PHONE,
            keyboard_type=ft.KeyboardType.PHONE,
            text_size=16,
            width=350
        )
        
        # Password field
        self.password_field = ft.TextField(
            label="Password",
            hint_text="Create a password",
            prefix_icon=ft.icons.Icons.LOCK,
            password=True,
            text_size=16,
            width=350
        )
        
        # Confirm password field
        self.confirm_password_field = ft.TextField(
            label="Confirm Password",
            hint_text="Confirm your password",
            prefix_icon=ft.icons.Icons.LOCK,
            password=True,
            text_size=16,
            width=350
        )
        
        # Error message text
        self.error_text = ft.Text(
            "",
            color=ft.Colors.RED_700,
            size=14,
            visible=False
        )
        
        # Success message text
        self.success_text = ft.Text(
            "",
            color=ft.Colors.GREEN_700,
            size=14,
            visible=False
        )
        
        # Register button
        self.register_button = ft.ElevatedButton(
            "Register",
            width=350,
            height=50,
            style=ft.ButtonStyle(
                bgcolor=ft.Colors.BLUE_700,
                color=ft.Colors.WHITE,
                shape=ft.RoundedRectangleBorder(radius=10)
            ),
            on_click=lambda e: self._handle_register_click(e)
        )
        
        # Login link
        login_text = ft.TextButton(
            "Already have an account? Login",
            on_click=lambda e: self.page.go("/login")
        )
        
        # Loading indicator
        self.loading_indicator = ft.ProgressRing(
            visible=False,
            width=30,
            height=30
        )
        
        return ft.Column(
            [
                ft.Container(height=30),
                title,
                subtitle,
                ft.Container(height=25),
                self.username_field,
                ft.Container(height=12),
                self.email_field,
                ft.Container(height=12),
                self.first_name_field,
                ft.Container(height=12),
                self.last_name_field,
                ft.Container(height=12),
                self.member_type_dropdown,
                ft.Container(height=12),
                self.phone_field,
                ft.Container(height=12),
                self.password_field,
                ft.Container(height=12),
                self.confirm_password_field,
                ft.Container(height=10),
                self.error_text,
                self.success_text,
                ft.Container(height=10),
                self.register_button,
                ft.Container(height=10),
                login_text,
                self.loading_indicator,
                ft.Container(height=30)
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0
        )
    
    async def _handle_register(self, e):
        """Handle register button click"""
        username = self.username_field.value
        email = self.email_field.value
        password = self.password_field.value
        confirm_password = self.confirm_password_field.value
        first_name = self.first_name_field.value
        last_name = self.last_name_field.value
        member_type = self.member_type_dropdown.value
        user_phone = self.phone_field.value
        
        # Validate inputs
        if not all([username, email, password, confirm_password, first_name, last_name, member_type]):
            self._show_error("Please fill in all required fields")
            return
        
        if password != confirm_password:
            self._show_error("Passwords do not match")
            return
        
        if len(password) < 8:
            self._show_error("Password must be at least 8 characters")
            return
        
        # Show loading
        self._set_loading(True)
        self.error_text.visible = False
        self.success_text.visible = False
        
        try:
            # Call API
            result = await api_service.register(
                username, email, password, first_name, last_name, member_type, user_phone
            )
            
            if result.get("success"):
                self._show_success("Registration successful! Please login.")
                # Clear fields
                self.clear_fields()
                # Navigate to login after delay
                self.page.go("/login")
            else:
                error = result.get("error", "Registration failed")
                self._show_error(error)
        except Exception as e:
            self._show_error(f"Connection error: {str(e)}")
        finally:
            self._set_loading(False)
    
    def _handle_register_click(self, e):
        """Wrapper to handle register button click - calls async handler"""
        asyncio.create_task(self._handle_register(e))
    
    def _show_error(self, message: str):
        """Show error message"""
        self.error_text.value = message
        self.error_text.visible = True
        self.success_text.visible = False
        self.page.update()
    
    def _show_success(self, message: str):
        """Show success message"""
        self.success_text.value = message
        self.success_text.visible = True
        self.error_text.visible = False
        self.page.update()
    
    def _set_loading(self, loading: bool):
        """Set loading state"""
        self.register_button.disabled = loading
        self.loading_indicator.visible = loading
        self.page.update()
    
    def clear_fields(self):
        """Clear input fields"""
        self.username_field.value = ""
        self.email_field.value = ""
        self.password_field.value = ""
        self.confirm_password_field.value = ""
        self.first_name_field.value = ""
        self.last_name_field.value = ""
        self.member_type_dropdown.value = None
        self.phone_field.value = ""
        self.error_text.visible = False
        self.success_text.visible = False
        self.page.update()