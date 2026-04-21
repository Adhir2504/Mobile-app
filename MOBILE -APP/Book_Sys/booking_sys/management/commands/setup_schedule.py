from django.core.management.base import BaseCommand
from booking_sys.models import Court, Availability, Slot
from datetime import time


class Command(BaseCommand):
    help = 'Setup availability schedules and time slots for all courts (8 AM - 6 PM, 1-hour slots)'

    def handle(self, *args, **options):
        self.stdout.write('⏰ Setting up schedules and time slots...')
        
        courts = Court.objects.all()
        
        if not courts.exists():
            self.stdout.write(self.style.ERROR('❌ No courts found. Please run "python manage.py seed_facilities" first.'))
            return
        
        # Time slots: 8:00 AM to 6:00 PM (1-hour intervals)
        time_slots = [
            (time(8, 0), time(9, 0)),    # 8:00 AM - 9:00 AM
            (time(9, 0), time(10, 0)),   # 9:00 AM - 10:00 AM
            (time(10, 0), time(11, 0)),  # 10:00 AM - 11:00 AM
            (time(11, 0), time(12, 0)),  # 11:00 AM - 12:00 PM
            (time(12, 0), time(13, 0)),  # 12:00 PM - 1:00 PM (Staff only)
            (time(13, 0), time(14, 0)),  # 1:00 PM - 2:00 PM
            (time(14, 0), time(15, 0)),  # 2:00 PM - 3:00 PM
            (time(15, 0), time(16, 0)),  # 3:00 PM - 4:00 PM
            (time(16, 0), time(17, 0)),  # 4:00 PM - 5:00 PM
            (time(17, 0), time(18, 0)),  # 5:00 PM - 6:00 PM
        ]
        
        total_availabilities = 0
        total_slots = 0
        
        for court in courts:
            self.stdout.write(f'\n📍 Processing: {court.court_name}')
            
            # Create availability for Monday to Saturday (Monday=0 to Saturday=5, Sunday=6 is closed)
            for day in range(6):  # 0-5 (Monday to Saturday only)
                availability, created = Availability.objects.get_or_create(
                    court=court,
                    day_of_week=day,
                    defaults={
                        'open_time': time(8, 0),   # 8:00 AM
                        'close_time': time(18, 0),  # 6:00 PM
                        'notes': 'Regular operating hours'
                    }
                )
                
                if created:
                    total_availabilities += 1
                    day_name = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'][day]
                    self.stdout.write(f'   ✅ Created availability for {day_name}')
            
            # Create time slots for Monday to Saturday only
            for day in range(6):  # 0-5 (Monday to Saturday only)
                for start_time, end_time in time_slots:
                    # Determine slot type (peak time for lunch hour 12-1 PM)
                    if start_time == time(12, 0):
                        slot_type = 'peak'
                    else:
                        slot_type = 'regular'
                    
                    slot, created = Slot.objects.get_or_create(
                        court=court,
                        day_of_week=day,
                        start_time=start_time,
                        end_time=end_time,
                        defaults={
                            'slot_type': slot_type,
                            'slot_status': 'available'
                        }
                    )
                    
                    if created:
                        total_slots += 1
            
            self.stdout.write(f'   🎯 Created {len(time_slots)} slots per day (Mon-Sat)')
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ Schedule setup complete!'))
        self.stdout.write(f'   📊 Total availabilities created: {total_availabilities}')
        self.stdout.write(f'   📊 Total time slots created: {total_slots}')
        self.stdout.write(f'   ⏰ Operating hours: 8:00 AM - 6:00 PM')
        self.stdout.write(f'   📅 Operating days: Monday - Saturday (Sunday closed)')
        self.stdout.write(f'   📅 Slots per court per day: {len(time_slots)}')
        self.stdout.write(f'\n✨ All courts are now ready for booking!')
