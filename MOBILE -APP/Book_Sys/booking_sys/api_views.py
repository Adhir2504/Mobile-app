"""
REST API Views for Mobile App
Provides JSON endpoints for the Flet mobile application
"""

from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.db import models
from django.db.models import Count
from datetime import timedelta
import json
import uuid

from .models import (
    User, Facility, Court, Slot, Booking, 
    Announcement, Availability
)


def parse_json_request(request):
    """Parse JSON from request body"""
    try:
        return json.loads(request.body)
    except:
        return {}


# ==================== AUTHENTICATION ====================

@require_http_methods(["POST"])
@csrf_exempt
def api_login(request):
    """API endpoint for user login"""
    data = parse_json_request(request)
    email = data.get('email', '')
    password = data.get('password', '')
    
    if not email or not password:
        return JsonResponse({'error': 'Email and password are required'}, status=400)
    
    user = authenticate(request, username=email, password=password)
    
    if user is not None:
        login(request, user)
        # Get or create token
        from rest_framework.authtoken.models import Token
        token, created = Token.objects.get_or_create(user=user)
        return JsonResponse({
            'success': True,
            'data': {
                'token': token.key,
                'user': {
                    'user_id': str(user.user_id),
                    'email': user.email,
                    'first_name': user.first_name,
                    'last_name': user.last_name,
                    'member_type': user.member_type,
                    'username': user.username
                }
            }
        })
    else:
        return JsonResponse({'error': 'Invalid email or password'}, status=401)


@require_http_methods(["POST"])
@csrf_exempt
def api_register(request):
    """API endpoint for user registration"""
    data = parse_json_request(request)
    
    username = data.get('username', '')
    email = data.get('email', '')
    password = data.get('password', '')
    first_name = data.get('first_name', '')
    last_name = data.get('last_name', '')
    member_type = data.get('member_type', 'student')
    user_phone = data.get('user_phone', '')
    
    # Validation
    if not all([username, email, password, first_name, last_name]):
        return JsonResponse({'error': 'All fields are required'}, status=400)
    
    # Check if user exists
    if User.objects.filter(email=email).exists():
        return JsonResponse({'error': 'Email already registered'}, status=400)
    
    if User.objects.filter(username=username).exists():
        return JsonResponse({'error': 'Username already taken'}, status=400)
    
    # Create user
    try:
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            member_type=member_type,
            user_phone=user_phone
        )
        
        # Create token
        from rest_framework.authtoken.models import Token
        token = Token.objects.create(user=user)
        
        return JsonResponse({
            'success': True,
            'data': {
                'token': token.key,
                'user': {
                    'user_id': str(user.user_id),
                    'email': user.email,
                    'username': user.username,
                    'first_name': user.first_name,
                    'last_name': user.last_name,
                    'member_type': user.member_type
                }
            }
        }, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@require_http_methods(["POST"])
@login_required
def api_logout(request):
    """API endpoint for user logout"""
    logout(request)
    return JsonResponse({'success': True, 'message': 'Logged out successfully'})


# ==================== FACILITIES ====================

@require_http_methods(["GET"])
def api_facilities(request):
    """API endpoint to get all facilities"""
    facility_type = request.GET.get('type', '')
    
    facilities = Facility.objects.all()
    if facility_type:
        facilities = facilities.filter(facility_type=facility_type)
    
    facilities_data = []
    for facility in facilities:
        courts = Court.objects.filter(facility=facility, court_status='available')
        facilities_data.append({
            'facility_id': str(facility.facility_id),
            'facility_name': facility.facility_name,
            'facility_type': facility.facility_type,
            'location': facility.location,
            'description': facility.description,
            'facility_status': facility.facility_status,
            'likes_count': facility.likes_count,
            'courts_count': courts.count(),
            'slug': facility.facility_name.lower().replace(' ', '-')
        })
    
    return JsonResponse({'success': True, 'data': facilities_data})


@require_http_methods(["GET"])
def api_facility_detail(request, slug):
    """API endpoint to get facility details"""
    # Find facility by slug (converted from name)
    facility_name = slug.replace('-', ' ')
    facilities = Facility.objects.filter(facility_name__icontains=facility_name)
    
    if not facilities.exists():
        return JsonResponse({'error': 'Facility not found'}, status=404)
    
    facility = facilities.first()
    courts = Court.objects.filter(facility=facility)
    
    return JsonResponse({
        'success': True,
        'data': {
            'facility_id': str(facility.facility_id),
            'facility_name': facility.facility_name,
            'facility_type': facility.facility_type,
            'location': facility.location,
            'description': facility.description,
            'facility_status': facility.facility_status,
            'likes_count': facility.likes_count,
            'image_url': facility.image_url,
            'slug': facility.facility_name.lower().replace(' ', '-'),
            'courts': [
                {
                    'court_id': str(court.court_id),
                    'court_name': court.court_name,
                    'sport_type': court.sport_type,
                    'capacity': court.capacity,
                    'court_status': court.court_status
                }
                for court in courts
            ]
        }
    })


@require_http_methods(["GET"])
def api_facility_courts(request, slug):
    """API endpoint to get courts for a facility"""
    facility_name = slug.replace('-', ' ')
    facilities = Facility.objects.filter(facility_name__icontains=facility_name)
    
    if not facilities.exists():
        return JsonResponse({'error': 'Facility not found'}, status=404)
    
    facility = facilities.first()
    date_str = request.GET.get('date')
    selected_date = None
    
    courts = Court.objects.filter(facility=facility, court_status='available')
    courts_data = []
    
    if date_str:
        from datetime import datetime
        try:
            selected_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            day_of_week = selected_date.weekday()
            
            for court in courts:
                # Get availability for this day
                try:
                    availability = Availability.objects.get(court=court, day_of_week=day_of_week)
                except Availability.DoesNotExist:
                    continue
                
                # Get available slots
                slots = Slot.objects.filter(
                    court=court,
                    day_of_week=day_of_week,
                    slot_status='available'
                ).order_by('start_time')
                
                # Filter available slots
                available_slots = []
                for slot in slots:
                    is_available = Booking.is_slot_available(
                        court, selected_date, slot.start_time, slot.end_time
                    )
                    if is_available:
                        available_slots.append({
                            'slot_id': str(slot.slot_id),
                            'start_time': str(slot.start_time),
                            'end_time': str(slot.end_time),
                            'day_of_week': slot.get_day_of_week_display()
                        })
                
                if available_slots:
                    courts_data.append({
                        'court_id': str(court.court_id),
                        'court_name': court.court_name,
                        'sport_type': court.sport_type,
                        'capacity': court.capacity,
                        'court_status': court.court_status,
                        'slots': available_slots
                    })
        except ValueError:
            pass
    
    return JsonResponse({
        'success': True,
        'data': courts_data,
        'facility': {
            'facility_id': str(facility.facility_id),
            'facility_name': facility.facility_name,
            'slug': facility.facility_name.lower().replace(' ', '-')
        }
    })


@require_http_methods(["GET"])
def api_search_facilities(request):
    """API endpoint to search facilities"""
    query = request.GET.get('q', '')
    
    facilities = Facility.objects.filter(
        facility_name__icontains=query
    ) | Facility.objects.filter(
        location__icontains=query
    )
    
    facilities_data = []
    for facility in facilities:
        courts = Court.objects.filter(facility=facility, court_status='available')
        facilities_data.append({
            'facility_id': str(facility.facility_id),
            'facility_name': facility.facility_name,
            'facility_type': facility.facility_type,
            'location': facility.location,
            'description': facility.description,
            'facility_status': facility.facility_status,
            'likes_count': facility.likes_count,
            'courts_count': courts.count(),
            'slug': facility.facility_name.lower().replace(' ', '-')
        })
    
    return JsonResponse({'success': True, 'data': facilities_data})


# ==================== BOOKINGS ====================

@require_http_methods(["GET"])
@login_required
def api_bookings(request):
    """API endpoint to get user's bookings"""
    bookings = Booking.objects.filter(
        user=request.user
    ).select_related('slot__court__facility').order_by('-booking_date', 'slot__start_time')
    
    bookings_data = []
    for booking in bookings:
        slot = booking.slot
        court = slot.court
        facility = court.facility
        
        bookings_data.append({
            'booking_id': str(booking.booking_id),
            'facility_name': facility.facility_name,
            'court_name': court.court_name,
            'booking_date': str(booking.booking_date),
            'start_time': str(slot.start_time),
            'end_time': str(slot.end_time),
            'status': booking.booking_status,
            'created_at': str(booking.created_at)
        })
    
    return JsonResponse({'success': True, 'data': bookings_data})


@require_http_methods(["POST"])
@login_required
@csrf_exempt
def api_create_booking(request):
    """API endpoint to create a booking"""
    data = parse_json_request(request)
    
    slot_id = data.get('slot_id', '')
    booking_date = data.get('booking_date', '')
    
    if not slot_id or not booking_date:
        return JsonResponse({'error': 'slot_id and booking_date are required'}, status=400)
    
    try:
        from datetime import datetime
        slot = Slot.objects.get(slot_id=slot_id)
        date_obj = datetime.strptime(booking_date, '%Y-%m-%d').date()
        
        # Check if slot is available
        if not Booking.is_slot_available(slot.court, date_obj, slot.start_time, slot.end_time):
            return JsonResponse({'error': 'This slot is no longer available'}, status=400)
        
        # Check booking limits
        weekly_bookings = Booking.get_user_weekly_bookings(request.user, slot.court.facility, date_obj)
        monthly_bookings = Booking.get_user_monthly_bookings(request.user, slot.court.facility, date_obj)
        
        if weekly_bookings.count() >= 1:
            return JsonResponse({'error': 'You have reached your weekly booking limit (1) for this facility'}, status=400)
        
        if monthly_bookings.count() >= 4:
            return JsonResponse({'error': 'You have reached your monthly booking limit (4) for this facility'}, status=400)
        
        # Create booking
        booking = Booking.objects.create(
            user=request.user,
            slot=slot,
            booking_date=date_obj,
            booking_status='confirmed'
        )
        
        return JsonResponse({
            'success': True,
            'data': {
                'booking_id': str(booking.booking_id),
                'slot_id': str(slot_id),
                'booking_date': booking_date
            }
        }, status=201)
        
    except Slot.DoesNotExist:
        return JsonResponse({'error': 'Slot not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@require_http_methods(["POST"])
@login_required
def api_cancel_booking(request, booking_id):
    """API endpoint to cancel a booking"""
    try:
        booking = Booking.objects.get(booking_id=booking_id, user=request.user)
        booking.booking_status = 'cancelled'
        booking.save()
        
        return JsonResponse({'success': True, 'message': 'Booking cancelled successfully'})
    except Booking.DoesNotExist:
        return JsonResponse({'error': 'Booking not found'}, status=404)


# ==================== USER PROFILE ====================

@require_http_methods(["GET"])
@login_required
def api_profile(request):
    """API endpoint to get user profile"""
    user = request.user
    return JsonResponse({
        'success': True,
        'data': {
            'user_id': str(user.user_id),
            'username': user.username,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'member_type': user.member_type,
            'user_phone': user.user_phone or '',
            'date_joined': str(user.date_joined.date())
        }
    })


@require_http_methods(["POST"])
@login_required
@csrf_exempt
def api_update_profile(request):
    """API endpoint to update user profile"""
    data = parse_json_request(request)
    
    user = request.user
    user.first_name = data.get('first_name', user.first_name)
    user.last_name = data.get('last_name', user.last_name)
    user.email = data.get('email', user.email)
    user.user_phone = data.get('user_phone', user.user_phone)
    
    try:
        user.save()
        return JsonResponse({
            'success': True,
            'data': {
                'user_id': str(user.user_id),
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'member_type': user.member_type,
                'user_phone': user.user_phone or ''
            }
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


# ==================== ANNOUNCEMENTS ====================

@require_http_methods(["GET"])
def api_announcements(request):
    """API endpoint to get announcements"""
    now = timezone.now()
    announcements = Announcement.objects.filter(
        status='published'
    ).filter(
        models.Q(publish_date__isnull=True) | models.Q(publish_date__lte=now)
    ).filter(
        models.Q(expiry_date__isnull=True) | models.Q(expiry_date__gte=now)
    ).order_by('-is_featured', '-created_at')[:10]
    
    announcements_data = []
    for ann in announcements:
        announcements_data.append({
            'id': str(ann.id),
            'title': ann.title,
            'content': ann.content,
            'created_at': str(ann.created_at),
            'is_featured': ann.is_featured
        })
    
    return JsonResponse({'success': True, 'data': announcements_data})


# ==================== AVAILABLE SLOTS ====================

@require_http_methods(["GET"])
def api_available_slots(request, facility_id):
    """API endpoint to get available slots for a facility"""
    try:
        facility = Facility.objects.get(facility_id=facility_id)
    except Facility.DoesNotExist:
        return JsonResponse({'error': 'Facility not found'}, status=404)
    
    date_str = request.GET.get('date')
    
    if not date_str:
        return JsonResponse({'error': 'Date parameter is required'}, status=400)
    
    from datetime import datetime
    try:
        selected_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        day_of_week = selected_date.weekday()
    except ValueError:
        return JsonResponse({'error': 'Invalid date format'}, status=400)
    
    courts = Court.objects.filter(facility=facility, court_status='available')
    slots_data = []
    
    for court in courts:
        try:
            availability = Availability.objects.get(court=court, day_of_week=day_of_week)
        except Availability.DoesNotExist:
            continue
        
        slots = Slot.objects.filter(
            court=court,
            day_of_week=day_of_week,
            slot_status='available'
        ).order_by('start_time')
        
        for slot in slots:
            is_available = Booking.is_slot_available(
                court, selected_date, slot.start_time, slot.end_time
            )
            if is_available:
                slots_data.append({
                    'slot_id': str(slot.id),
                    'court_name': court.court_name,
                    'start_time': str(slot.start_time),
                    'end_time': str(slot.end_time)
                })
    
    return JsonResponse({'success': True, 'data': slots_data})


# ==================== USER BOOKING STATUS ====================

@require_http_methods(["GET"])
@login_required
def api_user_booking_status(request, facility_id):
    """API endpoint to get user's booking status for a facility"""
    try:
        facility = Facility.objects.get(facility_id=facility_id)
    except Facility.DoesNotExist:
        return JsonResponse({'error': 'Facility not found'}, status=404)
    
    date_str = request.GET.get('date')
    
    if not date_str:
        return JsonResponse({'error': 'Date parameter is required'}, status=400)
    
    from datetime import datetime
    try:
        selected_date = datetime.strptime(date_str, '%Y-%m-%d').date()
    except ValueError:
        return JsonResponse({'error': 'Invalid date format'}, status=400)
    
    weekly_bookings = Booking.get_user_weekly_bookings(request.user, facility, selected_date)
    monthly_bookings = Booking.get_user_monthly_bookings(request.user, facility, selected_date)
    
    return JsonResponse({
        'success': True,
        'data': {
            'weekly_count': weekly_bookings.count(),
            'monthly_count': monthly_bookings.count(),
            'weekly_limit': 1,
            'monthly_limit': 4,
            'can_book_this_week': weekly_bookings.count() < 1,
            'can_book_this_month': monthly_bookings.count() < 4
        }
    })