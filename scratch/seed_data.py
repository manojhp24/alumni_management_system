import os
import django
from django.contrib.auth.models import User
from apps.authentication.models import StudentProfile, AlumniProfile

def seed():
    print("Seeding database records...")
    
    # 1. Update existing admin
    admin_user = User.objects.filter(username='admin').first()
    if admin_user:
        admin_user.first_name = "System"
        admin_user.last_name = "Admin"
        admin_user.email = "admin@mitmysore.in"
        admin_user.save()
        print("Updated admin details.")

    # 2. Update existing Manoj (Student)
    manoj_user = User.objects.filter(username='Manoj').first()
    if manoj_user:
        manoj_user.first_name = "Manoj"
        manoj_user.last_name = "Kumar"
        manoj_user.save()
        
        profile = getattr(manoj_user, 'student_profile', None)
        if profile:
            profile.bio = "Final year Computer Science student. Eager to connect with alumni working in software development."
            profile.save()
            print("Updated student Manoj's profile.")

    # 3. Update existing Rahul (Alumni)
    rahul_user = User.objects.filter(username='Rahul').first()
    if rahul_user:
        rahul_user.first_name = "Rahul"
        rahul_user.last_name = "Sharma"
        rahul_user.save()
        
        profile = getattr(rahul_user, 'alumni_profile', None)
        if profile:
            profile.bio = "Software Engineer at Google. Passionate about scalable microservices, backend architectures, and Python development."
            profile.achievements = "Promoted to Senior Software Engineer (L5).\nLed development of key storage engine component serving millions of active users.\nRegular mentor for local engineering colleges."
            profile.linkedin_url = "https://www.linkedin.com/in/rahulsharmagoogle"
            profile.department = "CSE"
            profile.save()
            print("Updated alumni Rahul's profile.")

    # 4. Create more mock students
    students_data = [
        {
            'username': 'student1',
            'first_name': 'Ananya',
            'last_name': 'Sen',
            'email': 'student1@example.com',
            'usn': '4MH21CS001',
            'dept': 'CSE',
            'batch': '2021-2025',
            'phone': '9988776655',
            'bio': 'Computer Science major. Passionate about machine learning, Web3 development, and UI/UX design. Coding club coordinator.'
        },
        {
            'username': 'student2',
            'first_name': 'Bhargav',
            'last_name': 'Rao',
            'email': 'student2@example.com',
            'usn': '4MH22IS042',
            'dept': 'ISE',
            'batch': '2022-2026',
            'phone': '9977665544',
            'bio': 'Information Science student. Fascinated by cloud computing architectures, backend databases, and DevOps practices.'
        },
        {
            'username': 'student3',
            'first_name': 'Charan',
            'last_name': 'Gowda',
            'email': 'student3@example.com',
            'usn': '4MH20EC015',
            'dept': 'ECE',
            'batch': '2020-2024',
            'phone': '9966554433',
            'bio': 'Electronics engineering student. Focus on robotics, microcontrollers, embedded C coding, and IoT smart grid applications.'
        }
    ]

    for data in students_data:
        if not User.objects.filter(username=data['username']).exists():
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password='password123',
                first_name=data['first_name'],
                last_name=data['last_name']
            )
            StudentProfile.objects.create(
                user=user,
                usn=data['usn'],
                department=data['dept'],
                batch=data['batch'],
                phone=data['phone'],
                bio=data['bio']
            )
            print(f"Created student user: {data['username']}")

    # 5. Create more mock alumni
    alumni_data = [
        {
            'username': 'alumni1',
            'first_name': 'Deepa',
            'last_name': 'Nair',
            'email': 'alumni1@example.com',
            'grad_year': 2018,
            'company': 'Infosys',
            'designation': 'System Associate',
            'dept': 'CSE',
            'phone': '8877665544',
            'linkedin': 'https://www.linkedin.com/in/deepanair',
            'bio': 'Working as a systems designer at Infosys. Specializing in enterprise Java architectures. Happy to connect and mentor.',
            'achievements': 'Awarded Best Employee of the Quarter (Q3 2024).\nCompleted AWS Certified Solutions Architect (Associate).\nLed migration of legacy system into AWS Cloud.',
            'status': 'APPROVED'
        },
        {
            'username': 'alumni2',
            'first_name': 'Eshwar',
            'last_name': 'Prasad',
            'email': 'alumni2@example.com',
            'grad_year': 2015,
            'company': 'Microsoft',
            'designation': 'Senior SDE',
            'dept': 'ISE',
            'phone': '8866554433',
            'linkedin': 'https://www.linkedin.com/in/eshwarprasad',
            'bio': 'Experienced engineer at Microsoft. Specializing in distributed systems, high-scale services, and platform reliability.',
            'achievements': 'Led migration of core microservices to Azure Serverless pipelines.\nFiled 2 patents in distributed database caching and sharding.',
            'status': 'APPROVED'
        },
        {
            'username': 'alumni3',
            'first_name': 'Farhan',
            'last_name': 'Khan',
            'email': 'alumni3@example.com',
            'grad_year': 2022,
            'company': 'Wipro',
            'designation': 'Software Engineer',
            'dept': 'ECE',
            'phone': '8855443322',
            'linkedin': 'https://www.linkedin.com/in/farhankhan',
            'bio': 'Wipro software developer. Specializing in Django backend APIs, Python scripts, and automated test automation suites.',
            'achievements': 'Contributed to 3 key opensource libraries.\nRecognized for automating client reporting workflows, saving 15 hours weekly.',
            'status': 'PENDING'
        }
    ]

    for data in alumni_data:
        if not User.objects.filter(username=data['username']).exists():
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password='password123',
                first_name=data['first_name'],
                last_name=data['last_name']
            )
            AlumniProfile.objects.create(
                user=user,
                graduation_year=data['grad_year'],
                company=data['company'],
                designation=data['designation'],
                department=data['dept'],
                phone=data['phone'],
                linkedin_url=data['linkedin'],
                bio=data['bio'],
                achievements=data['achievements'],
                approval_status=data['status']
            )
            print(f"Created alumni user: {data['username']} ({data['status']})")

    print("Database seeding completed successfully.")

seed()
