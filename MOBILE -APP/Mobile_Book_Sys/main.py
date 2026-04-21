"""
Main Application Entry Point
Sports Facility Booking Mobile App using Flet
"""

import flet as ft
from api_service import api_service

# Import all views
from views.login_view import LoginView
from views.register_view import RegisterView
from views.home_view import HomeView
from views.facilities_view import FacilitiesView
from views.facility_detail_view import FacilityDetailView
from views.courts_view import CourtsView
from views.bookings_view import BookingsView
from views.profile_view import ProfileView


class App:
    """Main application class"""
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "Sports Booking"
        self.page.theme = ft.Theme(
            color_scheme_seed=ft.Colors.BLUE,
            use_material3=True
        )
        self.page.padding = 0
        self.page.window_width = 400
        self.page.window_height = 700
        
        # Set initial view
        self._show_login()
    
    def _show_login(self):
        """Show login view"""
        self.page.views.clear()
        login_view = LoginView(self.page, self._on_login_success)
        self.page.views.append(login_view.get_view())
        self.page.update()
    
    def _show_register(self):
        """Show register view"""
        self.page.views.clear()
        register_view = RegisterView(self.page, self._on_register_success)
        self.page.views.append(register_view.get_view())
        self.page.update()
    
    def _show_home(self):
        """Show home view"""
        self.page.views.clear()
        home_view = HomeView(self.page, self._on_logout)
        self.page.views.append(home_view.get_view())
        self.page.update()
    
    def _show_facilities(self):
        """Show facilities view"""
        self.page.views.clear()
        facilities_view = FacilitiesView(self.page)
        self.page.views.append(facilities_view.get_view())
        self.page.update()
    
    def _show_facility_detail(self, facility_id: str):
        """Show facility detail view"""
        self.page.views.clear()
        detail_view = FacilityDetailView(self.page, facility_id)
        self.page.views.append(detail_view.get_view())
        self.page.update()
    
    def _show_courts(self, facility_id: str):
        """Show courts view"""
        self.page.views.clear()
        courts_view = CourtsView(self.page, facility_id)
        self.page.views.append(courts_view.get_view())
        self.page.update()
    
    def _show_bookings(self):
        """Show bookings view"""
        self.page.views.clear()
        bookings_view = BookingsView(self.page)
        self.page.views.append(bookings_view.get_view())
        self.page.update()
    
    def _show_profile(self):
        """Show profile view"""
        self.page.views.clear()
        profile_view = ProfileView(self.page, self._on_logout)
        self.page.views.append(profile_view.get_view())
        self.page.update()
    
    def _on_login_success(self):
        """Callback when login is successful"""
        self._show_home()
    
    def _on_register_success(self):
        """Callback when registration is successful"""
        self._show_login()
    
    def _on_logout(self):
        """Callback when logout is successful"""
        self._show_login()


def main(page: ft.Page):
    """Main entry point"""
    app = App(page)


# Run the application
if __name__ == "__main__":
    ft.run(main, view=ft.AppView.WEB_BROWSER)