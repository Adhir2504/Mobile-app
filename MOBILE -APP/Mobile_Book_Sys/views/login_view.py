"""
Login View
User authentication screen
"""

import flet as ft
import asyncio
from api_service import api_service


class LoginView:
    """Login screen for user authentication"""
    
    def __init__(self, page: ft.Page, on_login_success):
        self.page = page
        self.on_login_success = on_login_success
        self.email_field = None
        self.password_field = None
        self.login_button = None
        self.error_text = None
        self.loading = False
    
    def get_view(self) -> ft.View:
        """Return the login view"""
        return ft.View(
            route="/login",
            controls=[
                self._build_content()
            ],
            vertical_alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            padding=20
        )
    
    def _build_content(self) -> ft.Column:
        """Build the login form content"""
        # App title
        title = ft.Text(
            "Sports Facility Booking",
            size=28,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.BLUE_700
        )
        
        subtitle = ft.Text(
            "Login to your account",
            size=16,
            color=ft.Colors.GREY_600
        )
        
        # Email field
        self.email_field = ft.TextField(
            label="Email",
            hint_text="Enter your email",
            prefix_icon=ft.icons.Icons.EMAIL,
            keyboard_type=ft.KeyboardType.EMAIL,
            text_size=16,
            width=350,
            on_submit=self._handle_login
        )
        
        # Password field
        self.password_field = ft.TextField(
            label="Password",
            hint_text="Enter your password",
            prefix_icon=ft.icons.Icons.LOCK,
            password=True,
            text_size=16,
            width=350,
            on_submit=self._handle_login
        )
        
        # Error message text
        self.error_text = ft.Text(
            "",
            color=ft.Colors.RED_700,
            size=14,
            visible=False
        )
        
        # Login button
        self.login_button = ft.ElevatedButton(
            "Login",
            width=350,
            height=50,
            style=ft.ButtonStyle(
                bgcolor=ft.Colors.BLUE_700,
                color=ft.Colors.WHITE,
                shape=ft.RoundedRectangleBorder(radius=10)
            ),
            on_click=lambda e: self._handle_login_click(e)
        )
        
        # Register link
        register_text = ft.TextButton(
            "Don't have an account? Register",
            on_click=lambda e: self.page.go("/register")
        )
        
        # Loading indicator
        self.loading_indicator = ft.ProgressRing(
            visible=False,
            width=30,
            height=30
        )
        
        return ft.Column(
            [
                ft.Container(height=50),
                title,
                subtitle,
                ft.Container(height=30),
                self.email_field,
                ft.Container(height=15),
                self.password_field,
                ft.Container(height=10),
                self.error_text,
                ft.Container(height=10),
                self.login_button,
                ft.Container(height=10),
                register_text,
                self.loading_indicator,
                ft.Container(height=50)
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0
        )
    
    async def _handle_login(self, e):
        """Handle login button click"""
        email = self.email_field.value
        password = self.password_field.value
        
        # Validate inputs
        if not email or not password:
            self._show_error("Please enter both email and password")
            return
        
        # Show loading
        self._set_loading(True)
        self.error_text.visible = False
        
        try:
            # Call API
            result = await api_service.login(email, password)
            
            if result.get("success"):
                # Save token
                token = result.get("data", {}).get("token")
                if token:
                    api_service.save_token(token)
                
                # Navigate to home
                self.on_login_success()
            else:
                error = result.get("error", "Login failed")
                self._show_error(error)
        except Exception as e:
            self._show_error(f"Connection error: {str(e)}")
        finally:
            self._set_loading(False)
    
    def _handle_login_click(self, e):
        """Wrapper to handle login button click - calls async handler"""
        asyncio.create_task(self._handle_login(e))
    
    def _show_error(self, message: str):
        """Show error message"""
        self.error_text.value = message
        self.error_text.visible = True
        self.page.update()
    
    def _set_loading(self, loading: bool):
        """Set loading state"""
        self.loading = loading
        self.login_button.disabled = loading
        self.loading_indicator.visible = loading
        self.page.update()
    
    def clear_fields(self):
        """Clear input fields"""
        self.email_field.value = ""
        self.password_field.value = ""
        self.error_text.visible = False
        self.page.update()