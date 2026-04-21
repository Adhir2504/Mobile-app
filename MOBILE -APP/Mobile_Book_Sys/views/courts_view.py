"""
Courts View
Display courts for a facility and allow booking
"""

import flet as ft
from api_service import api_service
from datetime import datetime, timedelta


class CourtsView:
    """Courts list screen for a specific facility"""
    
    def __init__(self, page: ft.Page, facility_id: str):
        self.page = page
        self.facility_id = facility_id
        self.courts_list = None
        self.date_picker = None
        self.selected_date = None
        self.loading_indicator = None
        self.facility_name = "Facility"
    
    def get_view(self) -> ft.View:
        """Return the courts view"""
        return ft.View(
            f"/facility/{self.facility_id}/courts",
            controls=[
                self._build_content()
            ],
            vertical_alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            padding=0,
            scroll=ft.ScrollMode.AUTO
        )
    
    def _build_content(self) -> ft.Column:
        """Build the courts list content"""
        
        # App Bar
        app_bar = ft.Container(
            content=ft.Row(
                [
                    ft.IconButton(
                        icon=ft.icons.Icons.ARROW_BACK,
                        tooltip="Back",
                        on_click=lambda e: self.page.go(f"/facility/{self.facility_id}"),
                        icon_color=ft.Colors.WHITE
                    ),
                    ft.Text(
                        "Book a Court",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE
                    ),
                    ft.IconButton(
                        icon=ft.icons.Icons.CALENDAR_MONTH,
                        tooltip="Select Date",
                        on_click=self._show_date_picker,
                        icon_color=ft.Colors.WHITE
                    )
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            ),
            bgcolor=ft.Colors.BLUE_700,
            padding=15,
            border_radius=ft.border_radius.only(bottom_left=20, bottom_right=20)
        )
        
        # Date selector
        date_selector = ft.Container(
            content=ft.Row(
                [
                    ft.Icon(ft.icons.Icons.CALENDAR_TODAY, size=20, color=ft.Colors.BLUE_700),
                    ft.Text("Select Date:", size=14, weight=ft.FontWeight.W_500),
                    ft.Container(
                        content=ft.Text(
                            datetime.now().strftime("%Y-%m-%d"),
                            size=14,
                            color=ft.Colors.BLUE_700,
                            weight=ft.FontWeight.BOLD
                        ),
                        padding=10,
                        border=ft.border.all(1, ft.Colors.BLUE_700),
                        border_radius=8,
                        on_click=self._show_date_picker
                    ),
                    ft.IconButton(
                        icon=ft.icons.Icons.EDIT_CALENDAR,
                        on_click=self._show_date_picker,
                        icon_color=ft.Colors.BLUE_700
                    )
                ],
                spacing=10,
                alignment=ft.MainAxisAlignment.CENTER
            ),
            padding=20
        )
        
        # Courts List Container
        self.courts_list = ft.Container(
            content=ft.Text(
                "Loading courts...",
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
                date_selector,
                self.courts_list,
                self.loading_indicator
            ],
            spacing=0
        )
    
    async def _load_courts(self):
        """Load courts from API"""
        self.loading_indicator.visible = True
        self.courts_list.content = ft.Text(
            "Loading...",
            size=14,
            color=ft.Colors.GREY_600,
            text_align=ft.TextAlign.CENTER
        )
        self.page.update()
        
        try:
            result = await api_service.get_facility_courts(self.facility_id)
            if result.get("success"):
                courts = result.get("data", [])
                self._update_courts_list(courts)
            else:
                self._show_error("Failed to load courts")
        except Exception as e:
            self._show_error(f"Error: {str(e)}")
        
        self.loading_indicator.visible = False
        self.page.update()
    
    def _update_courts_list(self, courts):
        """Update the courts list display"""
        if not courts:
            self.courts_list.content = ft.Column(
                [
                    ft.Icon(ft.icons.Icons.SPORTS, size=60, color=ft.Colors.GREY_400),
                    ft.Container(height=10),
                    ft.Text(
                        "No courts available",
                        size=16,
                        color=ft.Colors.GREY_600
                    )
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=5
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
            
            # Sport icon
            sport_icon = self._get_sport_icon(court.get("sport_type", ""))
            
            items.append(
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Container(
                                        content=ft.Icon(sport_icon, size=28, color=ft.Colors.WHITE),
                                        width=55,
                                        height=55,
                                        border_radius=27,
                                        bgcolor=ft.Colors.ORANGE_700,
                                        alignment=ft.alignment.center
                                    ),
                                    ft.Column(
                                        [
                                            ft.Text(
                                                court.get("court_name", "Unknown"),
                                                size=16,
                                                weight=ft.FontWeight.BOLD
                                            ),
                                            ft.Text(
                                                court.get("sport_type", "N/A"),
                                                size=13,
                                                color=ft.Colors.GREY_600
                                            ),
                                            ft.Text(
                                                f"Capacity: {court.get('capacity', 0)} people",
                                                size=12,
                                                color=ft.Colors.GREY_500
                                            )
                                        ],
                                        spacing=2,
                                        expand=True
                                    ),
                                    ft.Container(
                                        content=ft.Text(
                                            court.get("court_status", "available").title(),
                                            size=11,
                                            color=ft.Colors.WHITE
                                        ),
                                        bgcolor=status_color,
                                        padding=ft.padding.only(left=10, right=10, top=4, bottom=4),
                                        border_radius=12
                                    )
                                ],
                                spacing=12,
                                alignment=ft.MainAxisAlignment.START
                            ),
                            ft.Container(height=15),
                            # Time slots
                            ft.Text(
                                "Available Time Slots",
                                size=14,
                                weight=ft.FontWeight.W_500
                            ),
                            ft.Container(height=8),
                            self._build_time_slots(court)
                        ],
                        spacing=5
                    ),
                    padding=15,
                    border=ft.border.all(1, ft.Colors.GREY_300),
                    border_radius=12,
                    margin=ft.margin.only(bottom=15)
                )
            )
        
        self.courts_list.content = ft.Column(items, spacing=0)
    
    def _build_time_slots(self, court) -> ft.Container:
        """Build time slots for a court"""
        # Generate sample time slots
        time_slots = [
            ("09:00", "10:00"),
            ("10:00", "11:00"),
            ("11:00", "12:00"),
            ("14:00", "15:00"),
            ("15:00", "16:00"),
            ("16:00", "17:00"),
            ("17:00", "18:00"),
            ("18:00", "19:00")
        ]
        
        # Randomly mark some as unavailable for demo
        import random
        unavailable = random.sample(range(len(time_slots)), 2)
        
        slots = []
        for i, (start, end) in enumerate(time_slots):
            is_available = i not in unavailable
            
            slots.append(
                ft.Container(
                    content=ft.Text(
                        f"{start} - {end}",
                        size=12,
                        color=ft.Colors.WHITE if is_available else ft.Colors.GREY_500
                    ),
                    bgcolor=ft.Colors.GREEN_700 if is_available else ft.Colors.GREY_300,
                    padding=ft.padding.only(left=12, right=12, top=6, bottom=6),
                    border_radius=15,
                    margin=ft.margin.only(right=8, bottom=8),
                    on_click=lambda e, c=court, s=start, en=end: self._book_slot(c, s, en) if is_available else None
                )
            )
        
        return ft.Container(
            content=ft.Row(
                slots[:4],
                wrap=True
            ),
            alignment=ft.alignment.center
        )
    
    def _get_sport_icon(self, sport_type: str) -> str:
        """Get icon based on sport type"""
        sport_type_lower = sport_type.lower() if sport_type else ""
        icons = {
            "basketball": ft.icons.Icons.SPORTS_BASKETBALL,
            "tennis": ft.icons.Icons.SPORTS_TENNIS,
            "badminton": ft.icons.Icons.SPORTS_BADMINTON,
            "swimming": ft.icons.Icons.POOL,
            "football": ft.icons.Icons.SPORTS_SOCCER,
            "volleyball": ft.icons.Icons.SPORTS_VOLLEYBALL,
            "gym": ft.icons.Icons.FITNESS_CENTER,
            "squash": ft.icons.Icons.SPORTS
        }
        return icons.get(sport_type_lower, ft.icons.Icons.SPORTS)
    
    async def _book_slot(self, court, start_time, end_time):
        """Handle booking a time slot"""
        # Show confirmation dialog
        booking_date = datetime.now().strftime("%Y-%m-%d")
        
        # For demo, show success message
        # In production, call API to create booking
        dialog = ft.AlertDialog(
            title=ft.Text("Confirm Booking"),
            content=ft.Text(
                f"Book {court.get('court_name')}\n"
                f"Date: {booking_date}\n"
                f"Time: {start_time} - {end_time}"
            ),
            actions=[
                ft.TextButton("Cancel", on_click=lambda e: self._close_dialog()),
                ft.ElevatedButton(
                    "Confirm",
                    on_click=lambda e: self._confirm_booking(court, start_time, end_time)
                )
            ]
        )
        self.page.dialog = dialog
        dialog.open = True
        self.page.update()
    
    def _close_dialog(self):
        """Close dialog"""
        self.page.dialog.open = False
        self.page.update()
    
    async def _confirm_booking(self, court, start_time, end_time):
        """Confirm booking"""
        self._close_dialog()
        
        # Show loading
        self.loading_indicator.visible = True
        self.page.update()
        
        try:
            # In production, call API
            # result = await api_service.create_booking(slot_id, booking_date)
            
            # Show success
            snack_bar = ft.SnackBar(
                content=ft.Text("Booking confirmed successfully!"),
                bgcolor=ft.Colors.GREEN_700
            )
            self.page.snack_bar = snack_bar
            snack_bar.open = True
            self.page.update()
            
            # Navigate to bookings
            self.page.go("/bookings")
            
        except Exception as e:
            # Show error
            snack_bar = ft.SnackBar(
                content=ft.Text(f"Booking failed: {str(e)}"),
                bgcolor=ft.Colors.RED_700
            )
            self.page.snack_bar = snack_bar
            snack_bar.open = True
        
        self.loading_indicator.visible = False
        self.page.update()
    
    def _show_date_picker(self, e=None):
        """Show date picker"""
        # For simplicity, using a basic date selection
        # In production, use proper date picker
        dates = [datetime.now() + timedelta(days=i) for i in range(7)]
        
        date_options = []
        for d in dates:
            date_options.append(
                ft.Container(
                    content=ft.Text(
                        d.strftime("%Y-%m-%d"),
                        size=14,
                        weight=ft.FontWeight.W_500
                    ),
                    padding=10,
                    border=ft.border.all(1, ft.Colors.BLUE_700),
                    border_radius=8,
                    on_click=lambda e, date=d: self._select_date(date)
                )
            )
        
        dialog = ft.AlertDialog(
            title=ft.Text("Select Date"),
            content=ft.Column(date_options, spacing=10),
            actions=[
                ft.TextButton("Close", on_click=lambda e: self._close_dialog())
            ]
        )
        self.page.dialog = dialog
        dialog.open = True
        self.page.update()
    
    def _select_date(self, date):
        """Select a date"""
        self.selected_date = date
        self._close_dialog()
        # Reload courts for selected date
        self.page.update()
    
    def _show_error(self, message: str):
        """Show error message"""
        self.courts_list.content = ft.Column(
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
        await self._load_courts()