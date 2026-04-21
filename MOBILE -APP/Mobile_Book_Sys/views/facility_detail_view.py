"""
Facility Detail View
Display detailed information about a specific facility
"""

import flet as ft
from api_service import api_service


class FacilityDetailView:
    """Facility detail screen showing full facility information"""
    
    def __init__(self, page: ft.Page, facility_id: str):
        self.page = page
        self.facility_id = facility_id
        self.facility_data = None
        self.detail_container = None
        self.courts_container = None
        self.loading_indicator = None
    
    def get_view(self) -> ft.View:
        """Return the facility detail view"""
        return ft.View(
            f"/facility/{self.facility_id}",
            controls=[
                self._build_content()
            ],
            vertical_alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            padding=0,
            scroll=ft.ScrollMode.AUTO
        )
    
    def _build_content(self) -> ft.Column:
        """Build the facility detail content"""
        
        # App Bar
        app_bar = ft.Container(
            content=ft.Row(
                [
                    ft.IconButton(
                        icon=ft.icons.Icons.ARROW_BACK,
                        tooltip="Back",
                        on_click=lambda e: self.page.go("/facilities"),
                        icon_color=ft.Colors.WHITE
                    ),
                    ft.Text(
                        "Facility Details",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE
                    ),
                    ft.IconButton(
                        icon=ft.icons.Icons.BOOK,
                        tooltip="Book Now",
                        on_click=self._go_to_courts,
                        icon_color=ft.Colors.WHITE
                    )
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            ),
            bgcolor=ft.Colors.BLUE_700,
            padding=15,
            border_radius=ft.border_radius.only(bottom_left=20, bottom_right=20)
        )
        
        # Detail Container
        self.detail_container = ft.Container(
            content=ft.Text(
                "Loading facility details...",
                size=14,
                color=ft.Colors.GREY_600,
                text_align=ft.TextAlign.CENTER
            ),
            padding=20,
            alignment=ft.alignment.center
        )
        
        # Courts Section Title
        courts_title = ft.Container(
            content=ft.Text(
                "Available Courts",
                size=18,
                weight=ft.FontWeight.BOLD
            ),
            padding=ft.padding.only(left=20, right=20, top=15, bottom=10)
        )
        
        # Courts Container
        self.courts_container = ft.Container(
            content=ft.Text(
                "Loading courts...",
                size=14,
                color=ft.Colors.GREY_600
            ),
            padding=20
        )
        
        # Book Button
        book_button = ft.Container(
            content=ft.ElevatedButton(
                "View Courts & Book",
                width=350,
                height=50,
                style=ft.ButtonStyle(
                    bgcolor=ft.Colors.GREEN_700,
                    color=ft.Colors.WHITE,
                    shape=ft.RoundedRectangleBorder(radius=10)
                ),
                on_click=self._go_to_courts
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
        
        return ft.Column(
            [
                app_bar,
                self.detail_container,
                courts_title,
                self.courts_container,
                book_button,
                self.loading_indicator
            ],
            spacing=0
        )
    
    async def _load_facility_detail(self):
        """Load facility details from API"""
        self.loading_indicator.visible = True
        self.page.update()
        
        try:
            result = await api_service.get_facility_detail(self.facility_id)
            if result.get("success"):
                self.facility_data = result.get("data", {})
                self._update_detail_display()
                # Also load courts
                await self._load_courts()
            else:
                self._show_error("Failed to load facility details")
        except Exception as e:
            self._show_error(f"Error: {str(e)}")
        
        self.loading_indicator.visible = False
        self.page.update()
    
    async def _load_courts(self):
        """Load courts for this facility"""
        try:
            result = await api_service.get_facility_courts(self.facility_id)
            if result.get("success"):
                courts = result.get("data", [])
                self._update_courts_display(courts)
        except Exception as e:
            print(f"Error loading courts: {e}")
    
    def _update_detail_display(self):
        """Update facility details display"""
        if not self.facility_data:
            return
        
        facility = self.facility_data
        
        # Status color
        status_color = ft.Colors.GREEN_700
        if facility.get("facility_status") == "maintenance":
            status_color = ft.Colors.ORANGE_700
        elif facility.get("facility_status") == "closed":
            status_color = ft.Colors.RED_700
        
        # Type icon
        icon = self._get_facility_icon(facility.get("facility_type", ""))
        
        self.detail_container.content = ft.Column(
            [
                # Header with icon and name
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Container(
                                content=ft.Icon(icon, size=40, color=ft.Colors.WHITE),
                                width=80,
                                height=80,
                                border_radius=40,
                                bgcolor=ft.Colors.BLUE_700,
                                alignment=ft.alignment.center
                            ),
                            ft.Column(
                                [
                                    ft.Text(
                                        facility.get("facility_name", "Unknown"),
                                        size=22,
                                        weight=ft.FontWeight.BOLD
                                    ),
                                    ft.Text(
                                        facility.get("facility_type", "").title(),
                                        size=14,
                                        color=ft.Colors.GREY_600
                                    ),
                                    ft.Container(
                                        content=ft.Text(
                                            facility.get("facility_status", "available").title(),
                                            size=12,
                                            color=ft.Colors.WHITE
                                        ),
                                        bgcolor=status_color,
                                        padding=ft.padding.only(left=10, right=10, top=4, bottom=4),
                                        border_radius=15
                                    )
                                ],
                                spacing=5,
                                expand=True
                            )
                        ],
                        spacing=15,
                        alignment=ft.MainAxisAlignment.START
                    ),
                    padding=20,
                    alignment=ft.alignment.center
                ),
                
                # Info cards
                ft.Container(
                    content=ft.Column(
                        [
                            self._build_info_row(ft.icons.Icons.LOCATION_ON, "Location", facility.get("location", "N/A")),
                            self._build_info_row(ft.icons.Icons.FAVORITE, "Likes", str(facility.get("likes_count", 0))),
                            self._build_info_row(ft.icons.Icons.SPORTS, "Courts", str(len(facility.get("courts", [])))),
                        ],
                        spacing=15
                    ),
                    padding=20
                ),
                
                # Description
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(
                                "Description",
                                size=16,
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Container(height=5),
                            ft.Text(
                                facility.get("description", "No description available"),
                                size=14,
                                color=ft.Colors.GREY_700
                            )
                        ],
                        spacing=5
                    ),
                    padding=20
                )
            ],
            spacing=0
        )
    
    def _build_info_row(self, icon, label, value) -> ft.Row:
        """Build an info row"""
        return ft.Row(
            [
                ft.Icon(icon, size=20, color=ft.Colors.BLUE_700),
                ft.Text(f"{label}:", size=14, weight=ft.FontWeight.W_500),
                ft.Text(value, size=14, color=ft.Colors.GREY_700)
            ],
            spacing=10
        )
    
    def _update_courts_display(self, courts):
        """Update courts display"""
        if not courts:
            self.courts_container.content = ft.Text(
                "No courts available",
                size=14,
                color=ft.Colors.GREY_600
            )
            return
        
        items = []
        for court in courts:
            # Status color
            status_color = ft.Colors.GREEN_700
            if court.get("court_status") == "maintenance":
                status_color = ft.Colors.ORANGE_700
            elif court.get("court_status") == "closed":
                status_color = ft.Colors.RED_700
            
            items.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Container(
                                content=ft.Icon(ft.icons.Icons.SPORTS_BASKETBALL, size=24, color=ft.Colors.WHITE),
                                width=45,
                                height=45,
                                border_radius=22,
                                bgcolor=ft.Colors.ORANGE_700,
                                alignment=ft.alignment.center
                            ),
                            ft.Column(
                                [
                                    ft.Text(
                                        court.get("court_name", "Unknown"),
                                        size=14,
                                        weight=ft.FontWeight.BOLD
                                    ),
                                    ft.Text(
                                        f"Sport: {court.get('sport_type', 'N/A')}",
                                        size=12,
                                        color=ft.Colors.GREY_600
                                    ),
                                    ft.Text(
                                        f"Capacity: {court.get('capacity', 0)} people",
                                        size=12,
                                        color=ft.Colors.GREY_600
                                    )
                                ],
                                spacing=2,
                                expand=True
                            ),
                            ft.Container(
                                content=ft.Text(
                                    court.get("court_status", "available").title(),
                                    size=10,
                                    color=ft.Colors.WHITE
                                ),
                                bgcolor=status_color,
                                padding=ft.padding.only(left=8, right=8, top=4, bottom=4),
                                border_radius=10
                            )
                        ],
                        spacing=12,
                        alignment=ft.MainAxisAlignment.START
                    ),
                    padding=12,
                    border=ft.border.all(1, ft.Colors.GREY_300),
                    border_radius=10,
                    margin=ft.margin.only(bottom=10)
                )
            )
        
        self.courts_container.content = ft.Column(items, spacing=0)
    
    def _get_facility_icon(self, facility_type: str) -> str:
        """Get icon based on facility type"""
        icons = {
            "sports": ft.icons.Icons.SPORTS_BASKETBALL,
            "recreation": ft.icons.Icons.PARK,
            "academic": ft.icons.Icons.SCHOOL,
            "other": ft.icons.Icons.LOCATION_CITY
        }
        return icons.get(facility_type, ft.icons.Icons.SPORTS)
    
    def _go_to_courts(self, e=None):
        """Navigate to courts/booking"""
        self.page.go(f"/facility/{self.facility_id}/courts")
    
    def _show_error(self, message: str):
        """Show error message"""
        self.detail_container.content = ft.Column(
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
        await self._load_facility_detail()