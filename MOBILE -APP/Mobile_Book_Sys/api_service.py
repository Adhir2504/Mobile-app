"""
API Service Module
Handles all HTTP requests to the Django backend REST API.
"""

import httpx
import os
from typing import Optional, Dict, Any

# API Base URL - Change this to your Django server address
API_BASE_URL = "http://127.0.0.1:8000"

# Storage file for auth token
TOKEN_FILE = "auth_token.txt"


class APIService:
    """Service class for handling all API calls to the Django backend"""
    
    def __init__(self):
        self.base_url = API_BASE_URL
        self.token = self._load_token()
        self.headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        if self.token:
            self.headers["Authorization"] = f"Token {self.token}"
    
    def _load_token(self) -> Optional[str]:
        """Load stored authentication token"""
        try:
            if os.path.exists(TOKEN_FILE):
                with open(TOKEN_FILE, 'r') as f:
                    return f.read().strip()
        except Exception:
            pass
        return None
    
    def save_token(self, token: str) -> None:
        """Save authentication token"""
        self.token = token
        self.headers["Authorization"] = f"Token {token}"
        try:
            with open(TOKEN_FILE, 'w') as f:
                f.write(token)
        except Exception:
            pass
    
    def clear_token(self) -> None:
        """Clear authentication token"""
        self.token = None
        if "Authorization" in self.headers:
            del self.headers["Authorization"]
        try:
            if os.path.exists(TOKEN_FILE):
                os.remove(TOKEN_FILE)
        except Exception:
            pass
    
    def is_authenticated(self) -> bool:
        """Check if user is authenticated"""
        return self.token is not None
    
    # ==================== AUTHENTICATION ====================
    
    async def login(self, email: str, password: str) -> Dict[str, Any]:
        """
        Login user with email and password
        POST /api/login/
        """
        url = f"{self.base_url}/api/login/"
        data = {
            "email": email,
            "password": password
        }
        return await self._post(url, data)
    
    async def register(self, username: str, email: str, password: str, 
                       first_name: str, last_name: str, member_type: str,
                       user_phone: str = "") -> Dict[str, Any]:
        """
        Register a new user
        POST /api/register/
        """
        url = f"{self.base_url}/api/register/"
        data = {
            "username": username,
            "email": email,
            "password": password,
            "first_name": first_name,
            "last_name": last_name,
            "member_type": member_type,
            "user_phone": user_phone
        }
        return await self._post(url, data)
    
    async def logout(self) -> Dict[str, Any]:
        """
        Logout user
        POST /api/logout/
        """
        url = f"{self.base_url}/api/logout/"
        result = await self._post(url, {})
        self.clear_token()
        return result
    
    # ==================== FACILITIES ====================
    
    async def get_facilities(self, facility_type: str = "") -> Dict[str, Any]:
        """
        Get all facilities
        GET /facilities/
        """
        url = f"{self.base_url}/facilities/"
        if facility_type:
            url += f"?type={facility_type}"
        return await self._get(url)
    
    async def get_facility_detail(self, facility_slug: str) -> Dict[str, Any]:
        """
        Get facility details by slug
        GET /facility/{slug}/
        """
        url = f"{self.base_url}/facility/{facility_slug}/"
        return await self._get(url)
    
    async def get_facility_courts(self, facility_slug: str, date: str = "") -> Dict[str, Any]:
        """
        Get courts for a facility
        GET /facility/{slug}/courts/
        """
        url = f"{self.base_url}/facility/{facility_slug}/courts/"
        if date:
            url += f"?date={date}"
        return await self._get(url)
    
    async def search_facilities(self, query: str) -> Dict[str, Any]:
        """
        Search facilities
        GET /search/?q={query}
        """
        url = f"{self.base_url}/search/?q={query}"
        return await self._get(url)
    
    # ==================== BOOKINGS ====================
    
    async def get_user_bookings(self) -> Dict[str, Any]:
        """
        Get current user's bookings
        GET /api/bookings/
        """
        url = f"{self.base_url}/api/bookings/"
        return await self._get(url)
    
    async def create_booking(self, slot_id: str, booking_date: str) -> Dict[str, Any]:
        """
        Create a new booking
        POST /api/booking/create/
        """
        url = f"{self.base_url}/api/booking/create/"
        data = {
            "slot_id": slot_id,
            "booking_date": booking_date
        }
        return await self._post(url, data)
    
    async def cancel_booking(self, booking_id: str) -> Dict[str, Any]:
        """
        Cancel a booking
        POST /booking/{booking_id}/cancel/
        """
        url = f"{self.base_url}/booking/{booking_id}/cancel/"
        return await self._post(url, {})
    
    async def get_available_slots(self, facility_id: str, date: str = "") -> Dict[str, Any]:
        """
        Get available slots for a facility
        GET /api/facility/{facility_id}/slots/
        """
        url = f"{self.base_url}/api/facility/{facility_id}/slots/"
        if date:
            url += f"?date={date}"
        return await self._get(url)
    
    # ==================== USER PROFILE ====================
    
    async def get_user_profile(self) -> Dict[str, Any]:
        """
        Get current user profile
        GET /profile/
        """
        url = f"{self.base_url}/profile/"
        return await self._get(url)
    
    async def update_user_profile(self, first_name: str, last_name: str, 
                                   email: str, user_phone: str) -> Dict[str, Any]:
        """
        Update user profile
        POST /profile/
        """
        url = f"{self.base_url}/profile/"
        data = {
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "user_phone": user_phone
        }
        return await self._post(url, data)
    
    # ==================== ANNOUNCEMENTS ====================
    
    async def get_announcements(self) -> Dict[str, Any]:
        """
        Get all announcements
        GET /api/announcements/
        """
        url = f"{self.base_url}/api/announcements/"
        return await self._get(url)
    
    # ==================== HTTP METHODS ====================
    
    async def _get(self, url: str) -> Dict[str, Any]:
        """Make GET request"""
        try:
            async with httpx.AsyncClient() as client:
                response = client.get(url, headers=self.headers, timeout=30.0)
                
                if response.status_code == 200:
                    return {"success": True, "data": response.json(), "status_code": 200}
                elif response.status_code == 401:
                    return {"success": False, "error": "Unauthorized. Please login again.", "status_code": 401}
                elif response.status_code == 404:
                    return {"success": False, "error": "Resource not found", "status_code": 404}
                else:
                    try:
                        error_data = response.json()
                        error_msg = error_data.get("error", error_data.get("message", "Unknown error"))
                    except:
                        error_msg = f"HTTP {response.status_code}"
                    return {"success": False, "error": error_msg, "status_code": response.status_code}
                    
        except httpx.ConnectError:
            return {"success": False, "error": "Cannot connect to server. Make sure Django server is running.", "status_code": 0}
        except httpx.TimeoutException:
            return {"success": False, "error": "Request timed out", "status_code": 0}
        except Exception as e:
            return {"success": False, "error": f"Connection error: {str(e)}", "status_code": 0}
    
    async def _post(self, url: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Make POST request"""
        try:
            async with httpx.AsyncClient() as client:
                response = client.post(url, headers=self.headers, json=data, timeout=30.0)
                
                if response.status_code in [200, 201]:
                    try:
                        return {"success": True, "data": response.json(), "status_code": response.status_code}
                    except:
                        return {"success": True, "message": "Operation successful", "status_code": response.status_code}
                elif response.status_code == 401:
                    return {"success": False, "error": "Unauthorized. Please login again.", "status_code": 401}
                elif response.status_code == 400:
                    try:
                        error_data = response.json()
                        # Format validation errors
                        if isinstance(error_data, dict):
                            error_msgs = []
                            for key, value in error_data.items():
                                if isinstance(value, list):
                                    error_msgs.append(f"{key}: {', '.join(str(v) for v in value)}")
                                else:
                                    error_msgs.append(f"{key}: {value}")
                            error_msg = "; ".join(error_msgs)
                        else:
                            error_msg = str(error_data)
                    except:
                        error_msg = "Bad request"
                    return {"success": False, "error": error_msg, "status_code": 400}
                elif response.status_code == 404:
                    return {"success": False, "error": "Resource not found", "status_code": 404}
                else:
                    try:
                        error_data = response.json()
                        error_msg = error_data.get("error", error_data.get("message", "Unknown error"))
                    except:
                        error_msg = f"HTTP {response.status_code}"
                    return {"success": False, "error": error_msg, "status_code": response.status_code}
                    
        except httpx.ConnectError:
            return {"success": False, "error": "Cannot connect to server. Make sure Django server is running.", "status_code": 0}
        except httpx.TimeoutException:
            return {"success": False, "error": "Request timed out", "status_code": 0}
        except Exception as e:
            return {"success": False, "error": f"Connection error: {str(e)}", "status_code": 0}
    
    async def _put(self, url: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Make PUT request"""
        try:
            async with httpx.AsyncClient() as client:
                response = client.put(url, headers=self.headers, json=data, timeout=30.0)
                
                if response.status_code in [200, 201]:
                    return {"success": True, "data": response.json(), "status_code": response.status_code}
                else:
                    return {"success": False, "error": f"HTTP {response.status_code}", "status_code": response.status_code}
        except Exception as e:
            return {"success": False, "error": f"Connection error: {str(e)}", "status_code": 0}
    
    async def _delete(self, url: str) -> Dict[str, Any]:
        """Make DELETE request"""
        try:
            async with httpx.AsyncClient() as client:
                response = client.delete(url, headers=self.headers, timeout=30.0)
                
                if response.status_code in [200, 204]:
                    return {"success": True, "message": "Deleted successfully", "status_code": response.status_code}
                else:
                    return {"success": False, "error": f"HTTP {response.status_code}", "status_code": response.status_code}
        except Exception as e:
            return {"success": False, "error": f"Connection error: {str(e)}", "status_code": 0}


# Global API service instance
api_service = APIService()