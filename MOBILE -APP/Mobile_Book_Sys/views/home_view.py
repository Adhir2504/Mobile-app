"""
Home/Dashboard View
Main screen after login showing overview and quick actions
"""

import flet as ft
from api_service import api_service


class HomeView:
    """Home/Dashboard screen showing overview"""
    
    def __init__(self, page: ft.Page, on_logout):
        self.page = page
        self.on_logout = on_logout
        self.refresh_button = None
        self.announcements_list = None
        self.facilities_list = None
        self.user_info = None
    
    def get_view(self) -> ft.View:
        """Return the home view"""
        return ft.View(
            "/home",
            controls=[
                self._build_content()
            ],
            vertical_alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            padding=0,
            scroll=ft.ScrollMode.AUTO
        )
    
    def _build_content(self) -> ft.Column:
        """Build the home/dashboard content"""
        
        # App Bar
        app_bar = ft.Container(
            content=ft.Row(
                [
                    ft.Text(
                        "Sports Booking",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE
                    ),
                    ft.IconButton(
                        icon=ft.icons.Icons.LOGOUT,
                        tooltip="Logout",
                        on_click=self._handle_logout,
                        icon_color=ft.Colors.WHITE
                    )
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            ),
            bgcolor=ft.Colors.BLUE_700,
            padding=15,
            border_radius=ft.border_radius.only(bottom_left=20, bottom_right=20)
        )
        
        # Welcome message
        self.user_info = ft.Container(
            content=ft.Column(
                [
                    ft.Text(
                        "Welcome!",
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.BLUE_700
                    ),
                    ft.Text(
                        "Book your favorite sports facilities",
                        size=14,
                        color=ft.Colors.GREY_600
                    )
                ],
                spacing=5
            ),
            padding=20,
            alignment=ft.alignment.center_left
        )
        
        # Quick Actions
        quick_actions = ft.Container(
            content=ft.Column(
                [
                    ft.Text(
                        "Quick Actions",
                        size=18,
                        weight=ft.FontWeight.BOLD
                    ),
                    ft.Container(height=10),
                    ft.Row(
                        [
                            self._build_action_card(
                                icon=ft.icons.Icons.SPORTS_BASKETBALL,
                                label="Facilities",
                                color=ft.Colors.ORANGE_700,
                                on_click=lambda e: self.page.go("/facilities")
                            ),
                            self._build_action_card(
                                icon=ft.icons.Icons.CALENDAR_MONTH,
                                label="My Bookings",
                                color=ft.Colors.GREEN_700,
                                on_click=lambda e: self.page.go("/bookings")
                            ),
                            self._build_action_card(
                                icon=ft.icons.Icons.PERSON,
                                label="Profile",
                                color=ft.Colors.PURPLE_700,
                                on_click=lambda e: self.page.go("/profile")
                            )
                        ],
                        spacing=15,
                        alignment=ft.MainAxisAlignment.CENTER
                    )
                ],
                spacing=5
            ),
            padding=20
        )
        
        # Announcements Section
        self.announcements_list = ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Text(
                                "Announcements",
                                size=18,
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.IconButton(
                                icon=ft.icons.Icons.REFRESH,
                                on_click=self._load_announcements,
                                icon_color=ft.Colors.BLUE_700
                            )
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    ),
                    ft.Container(height=10),
                    ft.Text(
                        "Loading...",
                        size=14,
                        color=ft.Colors.GREY_600
                    )
                ],
                spacing=5
            ),
            padding=20
        )
        
        # Loading indicator
        self.loading_indicator = ft.ProgressRing(
            visible=False,
            width=30,
            height=30
        )
        
        return ft.Column(
            [
                app_bar,
                self.user_info,
                quick_actions,
                self.announcements_list,
                self.loading_indicator
            ],
            spacing=0
        )
    
    def _build_action_card(self, icon, label, color, on_click) -> ft.Container:
        """Build a quick action card"""
        return ft.Container(
            content=ft.Column(
                [
                    ft.Container(
                        content=ft.Icon(icon, size=30, color=ft.Colors.WHITE),
                        width=60,
                        height=60,
                        border_radius=30,
                        bgcolor=color,
                        alignment=ft.alignment.center
                    ),
                    ft.Container(height=8),
                    ft.Text(label, size=12, weight=ft.FontWeight.W_500)
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=0
            ),
            on_click=on_click
        )
    
    async def _load_announcements(self, e):
        """Load announcements from API"""
        self.loading_indicator.visible = True
        self.page.update()
        
        try:
            result = await api_service.get_announcements()
            if result.get("success"):
                announcements = result.get("data", [])
                self._update_announcements(announcements)
        except Exception as e:
            print(f"Error loading announcements: {e}")
        
        self.loading_indicator.visible = False
        self.page.update()
    
    def _update_announcements(self, announcements):
        """Update announcements display"""
        if not announcements:
            self.announcements_list.content = ft.Column(
                [
                    ft.Text("Announcements", size=18, weight=ft.FontWeight.BOLD),
                    ft.Container(height=10),
                    ft.Text("No announcements available", size=14, color=ft.Colors.GREY_600)
                ],
                spacing=5
            )
        else:
            items = []
            for ann in announcements[:3]:  # Show top 3
                items.append(
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text(
                                    ann.get("title", ""),
                                    size=14,
                                    weight=ft.FontWeight.BOLD
                                ),
                                ft.Text(
                                    ann.get("content", ""),
                                    size=12,
                                    color=ft.Colors.GREY_600,
                                    max_lines=2
                                )
                            ],
                            spacing=3
                        ),
                        padding=10,
                        border=ft.border.all(1, ft.Colors.GREY_300),
                        border_radius=8,
                        margin=ft.margin.only(bottom=8)
                    )
                )
            
            self.announcements_list.content = ft.Column(
                [
                    ft.Row(
                        [
                            ft.Text("Announcements", size=18, weight=ft.FontWeight.BOLD),
                            ft.IconButton(
                                icon=ft.icons.Icons.REFRESH,
                                on_click=self._load_announcements,
                                icon_color=ft.Colors.BLUE_700
                            )
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    ),
                    ft.Container(height=10),
                    *items
                ],
                spacing=5
            )
    
    async def _handle_logout(self, e):
        """Handle logout"""
        await api_service.logout()
        self.on_logout()
    
    async def on_appear(self):
        """Called when view appears"""
        await self._load_announcements(None)