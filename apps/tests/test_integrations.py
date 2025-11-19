import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from django.utils.timezone import now
from datetime import date
from apps.models import Students, Employees, Groups, Debtors, Courses, Course_fees, Rooms


@pytest.mark.django_db
def test_dashboard_api_response():
    client = APIClient()

    room_data = []
    for i in range(5):
        room_data.append(Rooms(
            name='Apple',
            room_capacity=30,
            number_of_desk_chairs=30
        ))
    Rooms.objects.bulk_create(room_data)

    room = Rooms.objects.first()
    # Groups yaratish
    groups_data = []
    for i in range(3):
        groups_data.append(Groups(
            name=f"G{i}",
            st_number=1,
            time="18:00",
            days="dushanba",
            start_time="18:00",
            room_id=room
            # employees_id=None ni olib tashlash (agar nullable bo'lsa)
        ))
    Groups.objects.bulk_create(groups_data)

    group = Groups.objects.first()
    # Test ma'lumotlari yaratish
    # Students yaratish
    students_data = []
    for i in range(10):
        students_data.append(Students(
            first_name=f"Stu{i}",
            last_name="Test",
            phone_number=f"1234567{i:03d}",  # Unique phone numbers
            gender="Men",
            password="123",
            role="Student",
            group_id=group,
            employees_id=group.employees_id
        ))
    Students.objects.bulk_create(students_data)

    # Employees yaratish
    employees_data = []
    for i in range(5):
        employees_data.append(Employees(
            first_name=f"Emp{i}",
            last_name="Test",
            phone_number=f"9876543{i:03d}",  # Unique phone numbers
            gender="Men",
            role="Staff",
            birthday=date.today(),  # date.today() ishlatish
            branch="A",
            balance=0,
            paid=0,
            duty=0
        ))
    Employees.objects.bulk_create(employees_data)

    # Student va Employee objectlarini olish
    student = Students.objects.first()
    employee = Employees.objects.first()

    # Courses yaratish
    courses_data = []
    for i in range(4):
        courses_data.append(Courses(
            name=f"CourseX{i}",  # Unique names
            date=now(),
            updated_at=now(),
            attendance=False,
            student_id=student,
            employee_id=employee
        ))
    courses = Courses.objects.bulk_create(courses_data)

    # Bulk_create dan keyin courses objectlarini qayta olish
    course_objects = Courses.objects.all()
    first_course = course_objects.first()

    # Debtors yaratish
    debtors_data = []
    for i in range(2):
        debtors_data.append(Debtors(
            phone_number=f"99890{i + 1}23456",  # Unique phone numbers
            comment="late",
            course_id=first_course,
            student_id=student
        ))
    Debtors.objects.bulk_create(debtors_data)

    # Course_fees yaratish
    course_fees_data = []
    for i in range(7):
        course_fees_data.append(Course_fees(
            from_date=now(),
            course_id=first_course,
            amount=1000000
        ))
    Course_fees.objects.bulk_create(course_fees_data)

    # So'rov yuborish
    url = reverse("home")  # URL nomini to'g'ri kiriting
    response = client.get(url)

    # Tekshiruvlar
    assert response.status_code == 200

    response_data = response.json()
    expected_data = {
        "students_count": 10,
        "employees_count": 5,
        "groups_count": 3,
        "debtors_count": 2,
        "paid_this_month_count": 7,
        "none_students_count": 4
    }

    # Har bir fieldni alohida tekshirish (debug uchun)
    for key, expected_value in expected_data.items():
        assert key in response_data, f"'{key}' response da yo'q"
        assert response_data[
                   key] == expected_value, f"{key}: kutilgan {expected_value}, lekin {response_data[key]} olindi"

    # Yoki oddiy tekshirish
    # assert response_data == expected_data



