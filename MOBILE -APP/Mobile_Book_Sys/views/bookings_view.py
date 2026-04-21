"""
Bookings View
Display user's bookings and allow cancellation
"""

import flet as ft
from api_service import api_service


class BookingsView:
    """User's bookings list screen"""
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.bookings_list = None
        self.loading_indicator = None
        self.empty_state = None
    
    def get_view(self) -> ft.View:
        """Return the bookings view"""
        return ft.View(
            "/bookings",
            controls=[
                self._build_content()
            ],
            vertical_alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            padding=0,
            scroll=ft.ScrollMode.AUTO
        )
    
    def _build_content(self) -> ft.Column:
        """Build the bookings list content"""
        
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
                        "My Bookings",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE
                    ),
                    ft.IconButton(
                        icon=ft.icons.Icons.REFRESH,
                        tooltip="Refresh",
                        on_click=self._load_bookings,
                        icon_color=ft.Colors.WHITE
                    )
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            ),
            bgcolor=ft.Colors.BLUE_700,
            padding=15,
            border_radius=ft.border_radius.only(bottom_left=20, bottom_right=20)
        )
        
        # Stats summary
        stats_container = ft.Container(
            content=ft.Row(
                [
                    self._build_stat_card("Active", "0", ft.Colors.GREEN_700),
                    self._build_stat_card("Pending", "0", ft.Colors.ORANGE_700),
                    self._build_stat_card("Cancelled", "0", ft.Colors.RED_700)
                ],
                spacing=15,
                alignment=ft.MainAxisAlignment.CENTER
            ),
            padding=20
        )
        
        # Bookings List Container
        self.bookings_list = ft.Container(
            content=ft.Text(
                "Loading bookings...",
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
                stats_container,
                self.bookings_list,
                self.loading_indicator
            ],
            spacing=0
        )
    
    def _build_stat_card(self, label, value, color) -> ft.Container:
        """Build a stat card"""
        return ft.Container(
            content=ft.Column(
                [
                    ft.Text(
                        value,
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=color
                    ),
                    ft.Text(
                        label,
                        size=12,
                        color=ft.Colors.GREY_600
                    )
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=2
            ),
            width=100,
            padding=15,
            border=ft.border.all(1, color),
            border_radius=10
        )
    
    async def _load_bookings(self, e=None):
        """Load user's bookings from API"""
        self.loading_indicator.visible = True
        self.bookings_list.content = ft.Text(
            "Loading...",
            size=14,
            color=ft.Colors.GREY_600,
            text_align=ft.TextAlign.CENTER
        )
        self.page.update()
        
        try:
            result = await api_service.get_user_bookings()
            if result.get("success"):
                bookings = result.get("data", [])
                self._update_bookings_list(bookings)
            else:
                self._show_error("Failed to load bookings")
        except Exception as e:
            self._show_error(f"Error: {str(e)}")
        
        self.loading_indicator.visible = False
        self.page.update()
    
    def _update_bookings_list(self, bookings):
        """Update the bookings list display"""
        if not bookings:
            self.bookings_list.content = ft.Column(
                [
                    ft.Icon(ft.icons.Icons.EVENT_BUSY, size=60, color=ft.Colors.GREY_400),
                    ft.Container(height=10),
                    ft.Text(
                        "No bookings yet",
                        size=16,
                        color=ft.Colors.GREY_600
                    ),
                    ft.Container(height=5),
                    ft.Text(
                        "Book a facility to get started",
                        size=14,
                        color=ft.Colors.GREY_500
                    ),
                    ft.Container(height=15),
                    ft.ElevatedButton(
                        "Browse Facilities",
                        on_click=lambda e: self.page.go("/facilities"),
                        style=ft.ButtonStyle(
                            bgcolor=ft.Colors.BLUE_700,
                            color=ft.Colors.WHITE
                        )
                    )
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=5
            )
            return
        
        items = []
        active_count = 0
        pending_count = 0
        cancelled_count = 0
        
        for booking in bookings:
            status = booking.get("status", "confirmed")
            
            # Count stats
            if status == "confirmed":
                active_count += 1
            elif status == "pending":
                pending_count += 1
            else:
                cancelled_count += 1
            
            # Status color
            status_color = ft.Colors.GREEN_700
            if status == "pending":
                status_color = ft.Colors.ORANGE_700
            elif status == "cancelled":
                status_color = ft.Colors.RED_700
            
            # Icon
            icon = ft.icons.Icons.SPORTS_BASKETBALL
            
            items.append(
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Container(
                                        content=ft.Icon(icon, size=28, color=ft.Colors.WHITE),
                                        width=50,
                                        height=50,
                                        border_radius=25,
                                        bgcolor=ft.Colors.BLUE_700,
                                        alignment=ft.alignment.center
                                    ),
                                    ft.Column(
                                        [
                                            ft.Text(
                                                booking.get("facility_name", "Unknown"),
                                                size=15,
                                                weight=ft.FontWeight.BOLD
                                            ),
                                            ft.Text(
                                                booking.get("court_name", "N/A"),
                                                size=13,
                                                color=ft.Colors.GREY_600
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Icon(ft.icons.Icons.CALENDAR_TODAY, size=14, color=ft.Colors.GREY_500),
                                                    ft.Text(
                                                        booking.get("booking_date", "N/A"),
                                                        size=12,
                                                        color=ft.Colors.GREY_600
                                                    ),
                                                    ft.Icon(ft.icons.Icons.SCHEDULE, size=14, color=ft.Colors.GREY_500),
                                                    ft.Text(
                                                        f"{booking.get('start_time', '')} - {booking.get('end_time', '')}",
                                                        size=12,
                                                        color=ft.Colors.GREY_600
                                                    )
                                                ],
                                                spacing=5
                                            )
                                        ],
                                        spacing=2,
                                        expand=True
                                    ),
                                    ft.Container(
                                        content=ft.Text(
                                            status.title(),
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
                            ft.Container(height=10),
                            ft.Row(
                                [
                                    ft.ElevatedButton(
                                        "View Details",
                                        height=35,
                                        style=ft.ButtonStyle(
                                            bgcolor=ft.Colors.GREY_200,
                                            color=ft.Colors.BLUE_700
                                        ),
                                        on_click=lambda e, b=booking: self._view_booking_details(b)
                                    ),
                                    ft.Container(width=10),
                                    ft.ElevatedButton(
                                        "Cancel",
                                        height=35,
                                        style=ft.ButtonStyle(
                                            bgcolor=ft.Colors.RED_700,
                                            color=ft.Colors.WHITE
                                        ),
                                        on_click=lambda e, b=booking: self._cancel_booking(b)
                                    ) if status == "confirmed" else ft.Container()
                                ],
                                spacing=10
                            )
                        ],
                        spacing=5
                    ),
                    padding=15,
                    border=ft.border.all(1, ft.Colors.GREY_300),
                    border_radius=12,
                    margin=ft.margin.only(bottom=15)
                )
            )
        
        # Update stats
        self.bookings_list.content = ft.Column(items, spacing=0)
        
        # Update stat cards (would need to access them - simplified here)
    
    def _view_booking_details(self, booking):
        """View booking details"""
        dialog = ft.AlertDialog(
            title=ft.Text("Booking Details"),
            content=ft.Column(
                [
                    ft.Text(f"Facility: {booking.get('facility_name', 'N/A')}"),
                    ft.Text(f"Court: {booking.get('court_name', 'N/A')}"),
                    ft.Text(f"Date: {booking.get('booking_date', 'N/A')}"),
                    ft.Text(f"Time: {booking.get('start_time', '')} - {booking.get('end_time', '')}"),
                    ft.Text(f"Status: {booking.get('status', 'N/A').title()}")
                ],
                spacing=10
            ),
            actions=[
                ft.TextButton("Close", on_click=lambda e: self._close_dialog())
            ]
        )
        self.page.dialog = dialog
        dialog.open = True
        self.page.update()
    
    async def _cancel_booking(self, booking):
        """Cancel a booking"""
        # Show confirmation
        dialog = ft.AlertDialog(
            title=ft.Text("Cancel Booking"),
            content=ft.Text(f"Are you sure you want to cancel this booking?"),
            actions=[
                ft.TextButton("No", on_click=lambda e: self._close_dialog()),
                ft.ElevatedButton(
                    "Yes, Cancel",
                    bgcolor=ft.Colors.RED_700,
                    color=ft.Colors.WHITE,
                    on_click=lambda e: self._confirm_cancel(booking)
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
    
    async def _confirm_cancel(self, booking):
        """Confirm cancellation"""
        self._close_dialog()
        
        # Show loading
        self.loading_indicator.visible = True
        self.page.update()
        
        try:
            booking_id = booking.get("booking_id")
            result = await api_service.cancel_booking(booking_id)
            
            if result.get("success"):
                # Show success
                snack_bar = ft.SnackBar(
                    content=ft.Text("Booking cancelled successfully!"),
                    bgcolor=ft.Colors.GREEN_700
                )
                self.page.snack_bar = snack_bar
                snack_bar.open = True
                
                # Reload bookings
                await self._load_bookings()
            else:
                self._show_error("Failed to cancel booking")
        except Exception as e:
            self._show_error(f"Error: {str(e)}")
        
        self.loading_indicator.visible = False
        self.page.update()
    
    def _show_error(self, message: str):
        """Show error message"""
        self.bookings_list.content = ft.Column(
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
        await self._load_bookings()