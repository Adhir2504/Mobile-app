"""
Profile View
User profile screen with edit functionality
"""

import flet as ft
from api_service import api_service


class ProfileView:
    """User profile screen"""
    
    def __init__(self, page: ft.Page, on_logout):
        self.page = page
        self.on_logout = on_logout
        self.profile_container = None
        self.loading_indicator = None
        self.user_data = None
        
        # Edit fields
        self.first_name_field = None
        self.last_name_field = None
        self.email_field = None
        self.phone_field = None
    
    def get_view(self) -> ft.View:
        """Return the profile view"""
        return ft.View(
            "/profile",
            controls=[
                self._build_content()
            ],
            vertical_alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            padding=0,
            scroll=ft.ScrollMode.AUTO
        )
    
    def _build_content(self) -> ft.Column:
        """Build the profile content"""
        
        # App Bar
        app_bar = ft.Container(
            content=ft.Row(
                [
                    ft.IconButton(
                        icon=ft.icons.Icons.ARROW_BACK,
                        tooltip="Back",
                        on_click=lambda e: self.page.go("/home"),
                        icon_color=ft.Colors.WHITE
                    ),
                    ft.Text(
                        "My Profile",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE
                    ),
                    ft.IconButton(
                        icon=ft.icons.Icons.EDIT,
                        tooltip="Edit Profile",
                        on_click=self._toggle_edit_mode,
                        icon_color=ft.Colors.WHITE
                    )
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            ),
            bgcolor=ft.Colors.BLUE_700,
            padding=15,
            border_radius=ft.border_radius.only(bottom_left=20, bottom_right=20)
        )
        
        # Profile Container
        self.profile_container = ft.Container(
            content=ft.Text(
                "Loading profile...",
                size=14,
                color=ft.Colors.GREY_600,
                text_align=ft.TextAlign.CENTER
            ),
            padding=20,
            alignment=ft.alignment.center
        )
        
        # Loading indicator
        self.loading_indicator = ft.ProgressRing(
            visible=False,
            width=40,
            height=40
        )
        
        # Logout button
        logout_button = ft.Container(
            content=ft.ElevatedButton(
                "Logout",
                width=350,
                height=50,
                style=ft.ButtonStyle(
                    bgcolor=ft.Colors.RED_700,
                    color=ft.Colors.WHITE,
                    shape=ft.RoundedRectangleBorder(radius=10)
                ),
                on_click=self._handle_logout
            ),
            padding=20,
            alignment=ft.alignment.center
        )
        
        return ft.Column(
            [
                app_bar,
                self.profile_container,
                self.loading_indicator,
                logout_button
            ],
            spacing=0
        )
    
    async def _load_profile(self):
        """Load user profile from API"""
        self.loading_indicator.visible = True
        self.profile_container.content = ft.Text(
            "Loading...",
            size=14,
            color=ft.Colors.GREY_600,
            text_align=ft.TextAlign.CENTER
        )
        self.page.update()
        
        try:
            result = await api_service.get_user_profile()
            if result.get("success"):
                self.user_data = result.get("data", {})
                self._update_profile_display()
            else:
                self._show_error("Failed to load profile")
        except Exception as e:
            self._show_error(f"Error: {str(e)}")
        
        self.loading_indicator.visible = False
        self.page.update()
    
    def _update_profile_display(self):
        """Update profile display"""
        if not self.user_data:
            return
        
        user = self.user_data
        
        # Member type badge color
        type_color = ft.Colors.BLUE_700
        if user.get("member_type") == "staff":
            type_color = ft.Colors.PURPLE_700
        elif user.get("member_type") == "admin":
            type_color = ft.Colors.ORANGE_700
        
        self.profile_container.content = ft.Column(
            [
                # Avatar
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Container(
                                content=ft.Text(
                                    f"{user.get('first_name', '')[0]}{user.get('last_name', '')[0]}".upper(),
                                    size=32,
                                    weight=ft.FontWeight.BOLD,
                                    color=ft.Colors.WHITE
                                ),
                                width=100,
                                height=100,
                                border_radius=50,
                                bgcolor=ft.Colors.BLUE_700,
                                alignment=ft.alignment.center
                            ),
                            ft.Container(height=10),
                            ft.Text(
                                f"{user.get('first_name', '')} {user.get('last_name', '')}",
                                size=22,
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Container(
                                content=ft.Text(
                                    user.get("member_type", "member").title(),
                                    size=12,
                                    color=ft.Colors.WHITE
                                ),
                                bgcolor=type_color,
                                padding=ft.padding.only(left=15, right=15, top=5, bottom=5),
                                border_radius=15
                            )
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=5
                    ),
                    padding=20,
                    alignment=ft.alignment.center
                ),
                
                # Info section
                ft.Container(
                    content=ft.Column(
                        [
                            self._build_info_item(ft.icons.Icons.EMAIL, "Email", user.get("email", "N/A")),
                            self._build_info_item(ft.icons.Icons.PHONE, "Phone", user.get("user_phone", "Not set")),
                            self._build_info_item(ft.icons.Icons.BADGE, "Username", user.get("username", "N/A")),
                            self._build_info_item(ft.icons.Icons.CALENDAR_MONTH, "Member Since", 
                                                  user.get("date_joined", "N/A")),
                        ],
                        spacing=15
                    ),
                    padding=20
                )
            ],
            spacing=0
        )
    
    def _build_info_item(self, icon, label, value) -> ft.Container:
        """Build an info item"""
        return ft.Container(
            content=ft.Row(
                [
                    ft.Container(
                        content=ft.Icon(icon, size=22, color=ft.Colors.BLUE_700),
                        width=40,
                        height=40,
                        border_radius=20,
                        bgcolor=ft.Colors.BLUE_50,
                        alignment=ft.alignment.center
                    ),
                    ft.Column(
                        [
                            ft.Text(label, size=12, color=ft.Colors.GREY_600),
                            ft.Text(value, size=15, weight=ft.FontWeight.W_500)
                        ],
                        spacing=2,
                        expand=True
                    )
                ],
                spacing=12,
                alignment=ft.MainAxisAlignment.START
            ),
            padding=10,
            border=ft.border.all(1, ft.Colors.GREY_200),
            border_radius=10
        )
    
    def _toggle_edit_mode(self, e):
        """Toggle edit mode"""
        if not self.user_data:
            return
        
        user = self.user_data
        
        # Create edit fields
        self.first_name_field = ft.TextField(
            label="First Name",
            value=user.get("first_name", ""),
            prefix_icon=ft.icons.Icons.BADGE
        )
        self.last_name_field = ft.TextField(
            label="Last Name",
            value=user.get("last_name", ""),
            prefix_icon=ft.icons.Icons.BADGE
        )
        self.email_field = ft.TextField(
            label="Email",
            value=user.get("email", ""),
            prefix_icon=ft.icons.Icons.EMAIL,
            keyboard_type=ft.KeyboardType.EMAIL
        )
        self.phone_field = ft.TextField(
            label="Phone",
            value=user.get("user_phone", ""),
            prefix_icon=ft.icons.Icons.PHONE,
            keyboard_type=ft.KeyboardType.PHONE
        )
        
        # Error text
        self.error_text = ft.Text("", color=ft.Colors.RED_700, size=14, visible=False)
        
        dialog = ft.AlertDialog(
            title=ft.Text("Edit Profile"),
            content=ft.Column(
                [
                    self.first_name_field,
                    self.last_name_field,
                    self.email_field,
                    self.phone_field,
                    self.error_text
                ],
                spacing=15
            ),
            actions=[
                ft.TextButton("Cancel", on_click=lambda e: self._close_dialog()),
                ft.ElevatedButton(
                    "Save",
                    on_click=self._save_profile
                )
            ]
        )
        self.page.dialog = dialog
        dialog.open = True
        self.page.update()
    
    async def _save_profile(self, e):
        """Save profile changes"""
        first_name = self.first_name_field.value
        last_name = self.last_name_field.value
        email = self.email_field.value
        user_phone = self.phone_field.value
        
        # Validate
        if not all([first_name, last_name, email]):
            self.error_text.value = "Please fill in all required fields"
            self.error_text.visible = True
            self.page.update()
            return
        
        self._close_dialog()
        
        # Show loading
        self.loading_indicator.visible = True
        self.page.update()
        
        try:
            result = await api_service.update_user_profile(first_name, last_name, email, user_phone)
            
            if result.get("success"):
                # Show success
                snack_bar = ft.SnackBar(
                    content=ft.Text("Profile updated successfully!"),
                    bgcolor=ft.Colors.GREEN_700
                )
                self.page.snack_bar = snack_bar
                snack_bar.open = True
                
                # Reload profile
                await self._load_profile()
            else:
                self._show_error("Failed to update profile")
        except Exception as e:
            self._show_error(f"Error: {str(e)}")
        
        self.loading_indicator.visible = False
        self.page.update()
    
    def _close_dialog(self):
        """Close dialog"""
        self.page.dialog.open = False
        self.page.update()
    
    async def _handle_logout(self, e):
        """Handle logout"""
        await api_service.logout()
        self.on_logout()
    
    def _show_error(self, message: str):
        """Show error message"""
        self.profile_container.content = ft.Column(
            [
                ft.Icon(ft.icons.Icons.ERROR, size=60, color=ft.Colors.RED_400),
                ft.Container(height=10),
                ft.Text(message, size=14, color=ft.Colors.RED_600)
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=5
        )
    
    async def on_appear(self):
        """Called when view appears"""
        await self._load_profile()