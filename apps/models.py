from django.db.models import Model, CharField, DateTimeField, DecimalField, TextChoices, ImageField, ForeignKey, \
    CASCADE, TextField, IntegerField, BooleanField, ManyToManyField
from django.contrib.auth.models import AbstractUser


class Employees(Model):
    class RoleType(TextChoices):
        Teacher = 'Teacher', 'teacher'
        Cleaner = 'Cleaner', 'cleaner'
        Director = 'Director', 'director'
        Student = 'Student', 'student'

    first_name = CharField(max_length=100)
    last_name = CharField(max_length=100)
    phone_number = CharField(max_length=100)
    role = CharField(max_length=100, choices=RoleType, default=RoleType.Student)
    birthday = DateTimeField()
    password = CharField(max_length=100)
    gender = CharField(max_length=100)
    branch = CharField(max_length=100)
    images = ImageField(upload_to='employees', null=True, blank=True)
    monthly_salary = DecimalField(decimal_places=2, max_digits=20)
    date = DateTimeField()


class Paid_Employees(Model):
    sum = DecimalField(decimal_places=2, max_digits=20)
    must_be_paid = DecimalField(decimal_places=2, max_digits=20)
    employees = ForeignKey(Employees, on_delete=CASCADE, related_name='paid_employees')


class Groups(Model):
    name = CharField(max_length=100)
    st_number = IntegerField()
    time = CharField(max_length=100)
    days = DateTimeField()
    start_time = CharField(max_length=100)
    room = ForeignKey('apps.Rooms', CASCADE, related_name='rooms')
    employees = ForeignKey('apps.Employees', CASCADE, related_name='groups')
    course = ForeignKey('apps.Course', on_delete=CASCADE, related_name='groups')


class Attendance_studnet(Model):
    date = DateTimeField(auto_now_add=True)
    tick = BooleanField(default=False)
    student = ForeignKey('apps.Students', on_delete=CASCADE, related_name='attendances')
    group = ForeignKey('apps.Groups', on_delete=CASCADE, related_name='attendances')


class Attendance_emplyoyee(Model):
    date = DateTimeField(auto_now_add=True)
    tick = BooleanField(default=False)
    employee = ForeignKey('apps.Employees', on_delete=CASCADE, related_name='attendances')


class Rooms(Model):
    name = CharField(max_length=100)
    room_capacity = IntegerField()
    number_of_desk_chairs = IntegerField()


class Students(Model):
    class Gender(TextChoices):
        Women = 'Women', 'women'
        Men = 'Men', 'men'

    first_name = CharField(max_length=100)
    last_name = CharField(max_length=100)
    phone_number = CharField(max_length=100)
    gender = CharField(max_length=100, choices=Gender, default=Gender.Men)
    password = CharField(max_length=100)
    role = CharField(max_length=100)
    group = ManyToManyField('apps.Groups', related_name='students')


class Debtors(Model):
    comment = TextField()
    student = ForeignKey('apps.Students', CASCADE, related_name='debtors')
    course = ForeignKey('apps.Course', on_delete=CASCADE, related_name='debtors')


class Salary(Model):
    cost_value = DecimalField(decimal_places=2, max_digits=20)
    save = BooleanField(default=False)
    employee = ForeignKey('apps.Employees', CASCADE, related_name='salaries')


class Finance(Model):
    name = CharField(max_length=100)
    date = DateTimeField()
    receiver = CharField(max_length=100)
    amount = DecimalField(decimal_places=2, max_digits=20)
    category = CharField(max_length=100)


class Course(Model):
    name = CharField(max_length=100)
    amount = DecimalField(decimal_places=2, max_digits=20)
    student = ManyToManyField('apps.Students', related_name='courses')
    teacher = ForeignKey('apps.Employees', on_delete=CASCADE, related_name='courses')


class Piad_Course(Model):
    course = ForeignKey('apps.Course', on_delete=CASCADE, related_name='piad_courses')
    paid_date = DateTimeField()
    student = ForeignKey('apps.Students', on_delete=CASCADE, related_name='paid_courses')
    paid = BooleanField(default=False)
