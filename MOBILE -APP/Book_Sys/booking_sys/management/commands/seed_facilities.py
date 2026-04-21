from django.core.management.base import BaseCommand
from booking_sys.models import Facility, Court


class Command(BaseCommand):
    help = 'Seed facilities and courts with current database data'

    def handle(self, *args, **options):
        self.stdout.write('🌱 Seeding facilities and courts...')
        
        facilities_data = [
            {
                'name': 'Futsal Arena',
                'type': 'sports',
                'location': 'Gymnasium Complex',
                'description': 'Full-sized futsal court with digital scoreboards and spectator stands.',
                'image_url': 'https://d26itsb5vlqdeq.cloudfront.net//image/BBDE7CFD-C19F-3E2B-1A4FFA8F49C9FF7C',
                'status': 'available',
                'courts': [
                    {
                        'name': 'Court A',
                        'sport_type': 'Futsal',
                        'capacity': 15,
                        'notes': 'Main futsal court equipped for training and matches, with marked lines and goal posts.',
                        'image_url': 'https://media.istockphoto.com/id/179072181/photo/stadium.jpg?s=612x612&w=0&k=20&c=XX7ke1Zf4K19Is5GwH6gB8DlRMyzqkWQomiv5ROnmz0=',
                    },
                    {
                        'name': 'Court B',
                        'sport_type': 'Futsal',
                        'capacity': 12,
                        'notes': 'Main futsal court equipped for training and matches, with marked lines and goal posts.',
                        'image_url': 'https://cdn1.npcdn.net/userfiles/21669/image/01(3).jpg',
                    }
                ]
            },
            {
                'name': 'Indoor Badminton Hub',
                'type': 'sports',
                'location': 'Gymnasium Complex',
                'description': 'Four professional badminton courts with LED lighting and equipment rental.',
                'image_url': 'https://cdn.sporara.com/images/posts/February2024/pRv1adlmg2nqWI5OaNb6OipS7ZGzOV2WlNTOXffs.webp',
                'status': 'available',
                'courts': [
                    {
                        'name': 'Badminton Court A',
                        'sport_type': 'Badminton',
                        'capacity': 4,
                        'notes': 'Regulation-size badminton court with non-slip flooring and proper net setup.',
                        'image_url': 'https://img.freepik.com/premium-photo/courts-playing-tennis-badminton_274689-11024.jpg',
                    },
                    {
                        'name': 'Badminton Court B',
                        'sport_type': 'Badminton',
                        'capacity': 4,
                        'notes': 'Regulation-size badminton court with non-slip flooring and proper net setup.',
                        'image_url': 'https://img.freepik.com/premium-photo/courts-playing-tennis-badminton_274689-11024.jpg',
                    }
                ]
            },
            {
                'name': 'Fitness Center',
                'type': 'sports',
                'location': 'Gymnasium Complex',
                'description': 'Weight machines, cardio zone, stretching studio and locker rooms.',
                'image_url': 'https://i.shgcdn.com/e00d97e1-9260-4138-a987-1e1cb25c25d6/',
                'status': 'available',
                'courts': [
                    {
                        'name': 'Fitness Training Zone',
                        'sport_type': 'Fitness',
                        'capacity': 15,
                        'notes': 'Dedicated workout zone designed for endurance training with designated machine areas.',
                        'image_url': 'https://plus.unsplash.com/premium_photo-1661920538067-c48451160c72?fm=jpg&q=60&w=3000&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8MXx8Zml0bmVzcyUyMGNlbnRlcnxlbnwwfHwwfHx8MA%3D%3D',
                    },
                    {
                        'name': 'Weight Training Zone',
                        'sport_type': 'Gym',
                        'capacity': 20,
                        'notes': 'Dedicated workout zone designed for strength with designated machine areas.',
                        'image_url': 'https://images.unsplash.com/photo-1534438327276-14e5300c3a48?fm=jpg&q=60&w=3000&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8Z3ltfGVufDB8fDB8fHww',
                    }
                ]
            },
            {
                'name': 'Outdoor Volleyball Courts',
                'type': 'sports',
                'location': 'Outdoor',
                'description': 'Two outdoor volleyball courts with night lighting and shaded spectator seating.',
                'image_url': 'https://media.istockphoto.com/id/1325602124/photo/beach-volleyball-court-with-a-volleyball-ball-placed-in-the-sand.jpg?s=612x612&w=0&k=20&c=gT4K85oENgr0a7goMKKdoQsovUUDFgImuG7RUZCGUbM=',
                'status': 'available',
                'courts': [
                    {
                        'name': 'Sand Volleyball Court',
                        'sport_type': 'Volleyball',
                        'capacity': 12,
                        'notes': 'Standard sand volleyball court maintained for recreational and competitive play.',
                        'image_url': 'https://static.wixstatic.com/media/94433a_f120452996714e0793a9238d0767a4b3~mv2.jpg/v1/fill/w_1000,h_563,al_c,q_85,usm_0.66_1.00_0.01/94433a_f120452996714e0793a9238d0767a4b3~mv2.jpg',
                    },
                    {
                        'name': 'Street Volleyball Court',
                        'sport_type': 'Volleyball',
                        'capacity': 12,
                        'notes': 'Outdoor street-style volleyball court suitable for quick matches and practice.',
                        'image_url': 'https://sportcourt.com/wp-content/uploads/2024/09/110322_sc_1118_w100.jpg',
                    }
                ]
            },
            {
                'name': 'Indoor basketball',
                'type': 'sports',
                'location': 'Gymnasium Complex',
                'description': 'Indoor basketball pavilion with high-quality flooring, LED lighting, and changing rooms.',
                'image_url': 'https://i0.wp.com/laligatoronto.ca/wp-content/uploads/2023/08/indoor-basketball-courts-rental-in-toronto-la-liga-sports-complex.jpg?resize=1024%2C805&ssl=1',
                'status': 'available',
                'courts': [
                    {
                        'name': 'Court A',
                        'sport_type': 'Basketball',
                        'capacity': 12,
                        'notes': 'Professional indoor basketball court suitable for training, recreational games, and team practice.',
                        'image_url': 'https://www.tvs-sportssurfaces.com/wp-content/uploads/2022/06/basketball-flooring-installation-12-1.jpg',
                    },
                    {
                        'name': 'Court B',
                        'sport_type': 'Basketball',
                        'capacity': 12,
                        'notes': 'Professional indoor basketball court suitable for training, recreational games, and team practice.',
                        'image_url': 'https://www.torontomu.ca/content/dam/recreation/Facilities/Home_Court.jpg',
                    }
                ]
            },
            {
                'name': 'Table Tennis',
                'type': 'sports',
                'location': 'Gymnasium Complex',
                'description': 'Professional table tennis setup suitable for practice and friendly matches.',
                'image_url': 'https://www.sintensports.com.sg/wp-content/uploads/2024/11/10-table-tennis-tips-to-improve-your-game.jpg',
                'status': 'available',
                'courts': [
                    {
                        'name': 'Table A',
                        'sport_type': 'Table Tennis',
                        'capacity': 2,
                        'notes': 'High-quality table tennis setup ideal for practice rallies and friendly matches.',
                        'image_url': 'https://facility.osa.um.edu.mo/wp-content/uploads/2019/03/table-tennis-room-d.jpg',
                    },
                    {
                        'name': 'Table B',
                        'sport_type': 'Table Tennis',
                        'capacity': 2,
                        'notes': 'High-quality table tennis setup ideal for practice rallies and friendly matches.',
                        'image_url': 'https://facility.osa.um.edu.mo/wp-content/uploads/2019/03/table-tennis-room-d.jpg',
                    }
                ]
            },
            {
                'name': 'Boxing Studio',
                'type': 'sports',
                'location': 'Gymnasium Complex',
                'description': 'Dedicated boxing area with punching bags, gloves, speed bags, and training mats.',
                'image_url': 'https://betterme.world/articles/wp-content/uploads/2023/01/shutterstock_1654270936-scaled.jpg',
                'status': 'available',
                'courts': [
                    {
                        'name': 'Boxing Training Area',
                        'sport_type': 'Boxing',
                        'capacity': 12,
                        'notes': 'Boxing training zone equipped with gloves, speed bags, and padded floor mats.',
                        'image_url': 'https://susf.com.au/wp-content/uploads/2020/09/Boxing-Gym-scaled.jpg',
                    }
                ]
            },
            {
                'name': 'Yoga Studio',
                'type': 'recreation',
                'location': 'Gymnasium Complex',
                'description': 'Calm indoor studio designed for yoga, stretching, and mindfulness sessions.',
                'image_url': 'https://yogaunderthepalms.com/wp/wp-content/uploads/2023/06/teachers-146-1.jpg',
                'status': 'available',
                'courts': [
                    {
                        'name': 'Yoga Practice Room',
                        'sport_type': 'Yoga',
                        'capacity': 16,
                        'notes': 'Quiet yoga practice room with mats, soft lighting, and ample floor space.',
                        'image_url': 'https://thumbs.dreamstime.com/b/modern-interior-retreat-inspirational-quote-wall-yoga-mat-bright-airy-space-personal-features-design-394803857.jpg',
                    }
                ]
            },
            {
                'name': 'Indoor Volleyball Court',
                'type': 'sports',
                'location': 'Gymnasium Complex',
                'description': 'Full-size indoor volleyball court with polished flooring and LED lighting.',
                'image_url': 'https://img.olympics.com/images/image/private/t_s_pog_staticContent_hero_xl_2x/f_auto/v1536936974/primary/exvzqcvorticinejmmel',
                'status': 'available',
                'courts': [
                    {
                        'name': 'Court A',
                        'sport_type': 'Volleyball',
                        'capacity': 12,
                        'notes': 'Full-sized indoor volleyball court suitable for matches, drills, and team practice.',
                        'image_url': 'https://educationcity.qa/uploads/7837/601012363b712_Volleyball.JPG',
                    },
                    {
                        'name': 'Court B',
                        'sport_type': 'Volleyball',
                        'capacity': 12,
                        'notes': 'Full-sized indoor volleyball court suitable for matches, drills, and team practice.',
                        'image_url': 'https://media.istockphoto.com/id/183064576/photo/volleyball-in-an-empty-gym.jpg?s=612x612&w=0&k=20&c=e0-vpmiGYj9w0pPaaw8vsuUDlW1MonRHjG_Y7VILh-A=',
                    }
                ]
            },
            {
                'name': 'Dance Studio',
                'type': 'recreation',
                'location': 'Gymnasium Complex',
                'description': 'Spacious dance studio with wooden flooring, mirrors, and a built-in sound system.',
                'image_url': 'https://www.wellnessliving.com/blog/wp-content/uploads/2019/04/Dance-Studio-for-Adults.jpg',
                'status': 'available',
                'courts': [
                    {
                        'name': 'Dance Practice Floor',
                        'sport_type': 'Dance',
                        'capacity': 20,
                        'notes': 'A spacious, smooth, non-slip dance floor ideal for rehearsals. Clean, safe, and well-lit environment. Please use proper footwear and keep the area tidy.',
                        'image_url': 'https://images.squarespace-cdn.com/content/v1/55a618b8e4b0cad16bcc9c9f/1600299386677-AC7N3Z49374VPVGTROE3/studio+a+.jpg',
                    },
                    {
                        'name': 'Dance Practice Floor 2',
                        'sport_type': 'Dance',
                        'capacity': 15,
                        'notes': 'A spacious, smooth, non-slip dance floor ideal for rehearsals. Clean, safe, and well-lit environment. Please use proper footwear and keep the area tidy.',
                        'image_url': 'https://cdn.statically.io/img/www.danceworks.com/wp-content/uploads/new-JAKEOSMAN-2-scaled.jpeg?quality=100&f=auto',
                    }
                ]
            },
            {
                'name': 'Taekwondo Training Room',
                'type': 'sports',
                'location': 'Gymnasium Complex',
                'description': 'Training room with mats, kicking pads, and sparring space for taekwondo practice.',
                'image_url': 'https://static.trainheroic.com/covers/1622308019_orig.png',
                'status': 'available',
                'courts': [
                    {
                        'name': 'Taekwondo Dojang',
                        'sport_type': 'Taekwondo',
                        'capacity': 12,
                        'notes': 'Dojang-style training area designed for forms, kicking drills, and basic sparring.',
                        'image_url': 'https://chosuntkd.com/wp-content/uploads/2025/01/DSC09587-scaled-1.jpg',
                    }
                ]
            },
        ]
        
        total_facilities = 0
        total_courts = 0
        
        for facility_data in facilities_data:
            # Create facility
            facility, created = Facility.objects.get_or_create(
                facility_name=facility_data['name'],
                defaults={
                    'facility_type': facility_data['type'],
                    'location': facility_data['location'],
                    'description': facility_data['description'],
                    'image_url': facility_data['image_url'],
                    'facility_status': facility_data['status'],
                }
            )
            
            if created:
                total_facilities += 1
                self.stdout.write(f'✅ Created facility: {facility.facility_name}')
            else:
                self.stdout.write(f'⏩ Facility already exists: {facility.facility_name}')
            
            # Create courts
            for court_data in facility_data['courts']:
                court, created = Court.objects.get_or_create(
                    facility=facility,
                    court_name=court_data['name'],
                    defaults={
                        'sport_type': court_data['sport_type'],
                        'capacity': court_data['capacity'],
                        'notes': court_data['notes'],
                        'image_url': court_data['image_url'],
                        'court_status': 'available',
                    }
                )
                
                if created:
                    total_courts += 1
                    self.stdout.write(f'   🏟️  Created court: {court.court_name}')
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ Seeding complete!'))
        self.stdout.write(f'   📊 Facilities created: {total_facilities}')
        self.stdout.write(f'   📊 Courts created: {total_courts}')
        self.stdout.write(f'\n💡 Next step: Run "python manage.py setup_schedule" to create availability and time slots')
