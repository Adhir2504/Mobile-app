"""
Facilities List View
Display all available sports facilities
"""

import flet as ft
from api_service import api_service


class FacilitiesView:
    """Facilities list screen showing all available facilities"""
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.facilities_list = None
        self.filter_dropdown = None
        self.search_field = None
        self.loading_indicator = None
    
    def get_view(self) -> ft.View:
        """Return the facilities view"""
        return ft.View(
            "/facilities",
            controls=[
                self._build_content()
            ],
            vertical_alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            padding=0,
            scroll=ft.ScrollMode.AUTO
        )
    
    def _build_content(self) -> ft.Column:
        """Build the facilities list content"""
        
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
                        "Facilities",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE
                    ),
                    ft.IconButton(
                        icon=ft.icons.Icons.REFRESH,
                        tooltip="Refresh",
                        on_click=self._load_facilities,
                        icon_color=ft.Colors.WHITE
                    )
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            ),
            bgcolor=ft.Colors.BLUE_700,
            padding=15,
            border_radius=ft.border_radius.only(bottom_left=20, bottom_right=20)
        )
        
        # Search and Filter
        search_filter = ft.Container(
            content=ft.Column(
                [
                    ft.TextField(
                        hint_text="Search facilities...",
                        prefix_icon=ft.icons.Icons.SEARCH,
                        on_submit=self._handle_search,
                        text_size=14,
                        height=45
                    ),
                    ft.Container(height=10),
                    ft.Row(
                        [
                            ft.Dropdown(
                                hint_text="Filter by type",
                                width=160,
                                options=[
                                    ft.dropdown.Option("", "All Types"),
                                    ft.dropdown.Option("sports", "Sports"),
                                    ft.dropdown.Option("recreation", "Recreation"),
                                    ft.dropdown.Option("academic", "Academic"),
                                    ft.dropdown.Option("other", "Other")
                                ],
                                on_change=self._handle_filter
                            ),
                            ft.Container(width=10),
                            ft.Dropdown(
                                hint_text="Sort by",
                                width=160,
                                options=[
                                    ft.dropdown.Option("name", "Name"),
                                    ft.dropdown.Option("popular", "Most Popular"),
                                    ft.dropdown.Option("type", "Type")
                                ],
                                on_change=self._handle_sort
                            )
                        ],
                        spacing=10
                    )
                ],
                spacing=5
            ),
            padding=20
        )
        
        # Facilities List Container
        self.facilities_list = ft.Container(
            content=ft.Text(
                "Loading facilities...",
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
        
        return ft.Column(
            [
                app_bar,
                search_filter,
                self.facilities_list,
                self.loading_indicator
            ],
            spacing=0
        )
    
    async def _load_facilities(self, e=None, facility_type: str = ""):
        """Load facilities from API"""
        self.loading_indicator.visible = True
        self.facilities_list.content = ft.Text(
            "Loading...",
            size=14,
            color=ft.Colors.GREY_600,
            text_align=ft.TextAlign.CENTER
        )
        self.page.update()
        
        try:
            result = await api_service.get_facilities(facility_type)
            if result.get("success"):
                facilities = result.get("data", [])
                self._update_facilities_list(facilities)
            else:
                self._show_error("Failed to load facilities")
        except Exception as e:
            self._show_error(f"Error: {str(e)}")
        
        self.loading_indicator.visible = False
        self.page.update()
    
    def _update_facilities_list(self, facilities):
        """Update the facilities list display"""
        if not facilities:
            self.facilities_list.content = ft.Column(
                [
                    ft.Icon(ft.icons.Icons.SPORTS, size=60, color=ft.Colors.GREY_400),
                    ft.Container(height=10),
                    ft.Text(
                        "No facilities found",
                        size=16,
                        color=ft.Colors.GREY_600
                    )
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=5
            )
            return
        
        items = []
        for facility in facilities:
            # Determine icon based on facility type
            icon = self._get_facility_icon(facility.get("facility_type", ""))
            
            # Status color
            status_color = ft.Colors.GREEN_700
            if facility.get("facility_status") == "maintenance":
                status_color = ft.Colors.ORANGE_700
            elif facility.get("facility_status") == "closed":
                status_color = ft.Colors.RED_700
            
            items.append(
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Container(
                                        content=ft.Icon(icon, size=30, color=ft.Colors.WHITE),
                                        width=50,
                                        height=50,
                                        border_radius=25,
                                        bgcolor=ft.Colors.BLUE_700,
                                        alignment=ft.alignment.center
                                    ),
                                    ft.Column(
                                        [
                                            ft.Text(
                                                facility.get("facility_name", "Unknown"),
                                                size=16,
                                                weight=ft.FontWeight.BOLD
                                            ),
                                            ft.Text(
                                                facility.get("location", ""),
                                                size=12,
                                                color=ft.Colors.GREY_600
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Container(
                                                        content=ft.Text(
                                                            facility.get("facility_status", "available").title(),
                                                            size=10,
                                                            color=ft.Colors.WHITE
                                                        ),
                                                        bgcolor=status_color,
                                                        padding=ft.padding.only(left=8, right=8, top=2, bottom=2),
                                                        border_radius=10
                                                    ),
                                                    ft.Text(
                                                        f"❤️ {facility.get('likes_count', 0)}",
                                                        size=12,
                                                        color=ft.Colors.GREY_600
                                                    )
                                                ],
                                                spacing=10
                                            )
                                        ],
                                        spacing=2,
                                        expand=True
                                    ),
                                    ft.IconButton(
                                        icon=ft.icons.Icons.CHEVRON_RIGHT,
                                        on_click=lambda e, f=facility: self._go_to_detail(f)
                                    )
                                ],
                                spacing=10,
                                alignment=ft.MainAxisAlignment.START
                            ),
                            ft.Container(height=8),
                            ft.Text(
                                facility.get("description", "")[:100] + "..." if len(facility.get("description", "")) > 100 else facility.get("description", ""),
                                size=12,
                                color=ft.Colors.GREY_700,
                                max_lines=2
                            ),
                            ft.Container(height=5),
                            ft.Text(
                                f"Courts: {facility.get('courts_count', 0)}",
                                size=11,
                                color=ft.Colors.GREY_500
                            )
                        ],
                        spacing=5
                    ),
                    padding=15,
                    border=ft.border.all(1, ft.Colors.GREY_300),
                    border_radius=12,
                    margin=ft.margin.only(bottom=12),
                    on_click=lambda e, f=facility: self._go_to_detail(f)
                )
            )
        
        self.facilities_list.content = ft.Column(items, spacing=0)
    
    def _get_facility_icon(self, facility_type: str) -> str:
        """Get icon based on facility type"""
        icons = {
            "sports": ft.icons.Icons.SPORTS_BASKETBALL,
            "recreation": ft.icons.Icons.PARK,
            "academic": ft.icons.Icons.SCHOOL,
            "other": ft.icons.Icons.LOCATION_CITY
        }
        return icons.get(facility_type, ft.icons.Icons.SPORTS)
    
    def _go_to_detail(self, facility):
        """Navigate to facility detail"""
        # Store facility data in page session
        self.page.session.set("current_facility", facility)
        self.page.go(f"/facility/{facility.get('facility_id', '')}")
    
    def _handle_search(self, e):
        """Handle search"""
        query = e.control.value
        if query:
            self.page.go(f"/search?q={query}")
    
    def _handle_filter(self, e):
        """Handle filter change"""
        facility_type = e.control.value
        self._load_facilities(facility_type=facility_type)
    
    def _handle_sort(self, e):
        """Handle sort change"""
        # For now, just reload - could implement client-side sorting
        self._load_facilities()
    
    def _show_error(self, message: str):
        """Show error message"""
        self.facilities_list.content = ft.Column(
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
        await self._load_facilities(None)