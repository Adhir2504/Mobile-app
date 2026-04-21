# Sports Facility Booking Mobile App

A complete mobile application built with Python Flet framework that connects to your Django backend API for booking sports facilities.

## 📱 Project Structure

```
Mobile_Book_Sys/
├── main.py                 # Application entry point
├── api_service.py          # API service layer (handles all HTTP requests)
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── views/                 # UI Views/Screens
    ├── login_view.py      # Login screen
    ├── register_view.py   # Registration screen
    ├── home_view.py       # Dashboard/Home screen
    ├── facilities_view.py # Facilities list screen
    ├── facility_detail_view.py  # Facility details screen
    ├── courts_view.py     # Courts & booking screen
    ├── bookings_view.py   # User's bookings screen
    └── profile_view.py    # User profile screen
```

## 🚀 Features

### Authentication
- ✅ Login with email and password
- ✅ User registration with member type selection
- ✅ JWT/Token-based authentication
- ✅ Secure token storage
- ✅ Auto-login on app restart

### Facilities Management
- ✅ Browse all sports facilities
- ✅ Filter by facility type (Sports, Recreation, Academic)
- ✅ Search facilities
- ✅ View facility details
- ✅ See available courts

### Booking System
- ✅ View available courts
- ✅ Select date and time slots
- ✅ Create new bookings
- ✅ View all user bookings
- ✅ Cancel bookings

### User Profile
- ✅ View profile information
- ✅ Edit profile details
- ✅ Logout functionality

### UI/UX
- ✅ Modern, clean mobile design
- ✅ Loading indicators
- ✅ Error messages and notifications
- ✅ Smooth navigation between screens

## 🛠️ Installation

### 1. Install Python Dependencies

```bash
cd Mobile_Book_Sys
pip install -r requirements.txt
```

Or install flet directly:

```bash
pip install flet
```

### 2. Configure API Base URL

Edit `api_service.py` and update the `API_BASE_URL` if your Django server runs on a different address:

```python
API_BASE_URL = "http://127.0.0.1:8000/api"
```

### 3. Start Your Django Backend

Make sure your Django server is running:

```bash
cd Book_Sys
python manage.py runserver
```

### 4. Run the Mobile App

```bash
python main.py
```

The app will open in a new window. You can also run it as a web app:

```bash
flit main.py --web
```

## 📋 API Endpoints

The app expects the following API endpoints on your Django backend:

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/login/` | POST | User login |
| `/api/register/` | POST | User registration |
| `/api/logout/` | POST | User logout |
| `/api/facilities/` | GET | List all facilities |
| `/api/facility/{id}/` | GET | Get facility details |
| `/api/facility/{id}/courts/` | GET | Get facility courts |
| `/api/bookings/` | GET | Get user bookings |
| `/api/booking/create/` | POST | Create a booking |
| `/api/booking/{id}/cancel/` | POST | Cancel a booking |
| `/api/profile/` | GET/POST | Get/Update user profile |
| `/api/announcements/` | GET | Get announcements |

## 🔧 Customization

### Adding More Screens

1. Create a new view file in `views/` directory
2. Create a class that implements `get_view()` method
3. Import and add the view to `main.py`

### Modifying the Theme

Edit the theme settings in `main.py`:

```python
self.page.theme = ft.Theme(
    color_scheme_seed=ft.colors.BLUE,
    use_material3=True
)
```

### Changing Colors

Update the color constants in each view file to match your brand colors.

## 📱 Running on Mobile

### Android
```bash
flet build apk --platform android
```

### iOS
```bash
flet build ipa --platform ios
```

### Web
```bash
flet build web --platform web
```

## 🎯 Demo Mode

The app includes mock data for demonstration purposes. To switch to real API calls:

1. Open `api_service.py`
2. Replace the mock response methods with actual HTTP requests using `httpx` or `requests` library
3. Update the `_get`, `_post`, etc. methods to make real API calls

Example with `httpx`:

```python
import httpx

async def _get(self, url: str) -> Dict[str, Any]:
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=self.headers)
        return response.json()
```

## 📄 License

This project is for educational purposes.

## 👨‍💻 Author

Created for demonstration of mobile app development with Python Flet.