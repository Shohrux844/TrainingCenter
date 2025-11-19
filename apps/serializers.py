from django.db.models import Sum
from rest_framework.fields import CharField
from rest_framework.relations import PrimaryKeyRelatedField
from rest_framework.serializers import ModelSerializer, SerializerMethodField, Serializer
from apps.models import Groups, Employees, Students, Debtors, Rooms, \
    Finance, Course, Attendance_studnet, Attendance_emplyoyee, Piad_Course, Paid_Employees


class DashboardSerializer(Serializer):
    students_count = SerializerMethodField()
    employees_count = SerializerMethodField()
    groups_count = SerializerMethodField()
    debtors_count = SerializerMethodField()
    paid_this_month_count = SerializerMethodField()
    none_students_count = SerializerMethodField()

    def get_students_count(self, obj):
        return Students.objects.count()

    def get_employees_count(self, obj):
        return Employees.objects.count()

    def get_groups_count(self, obj):
        return Groups.objects.count()

    def get_debtors_count(self, obj):
        return Debtors.objects.count()

    def get_paid_this_month_count(self, obj):
        return Piad_Course.objects.filter(paid=True).count()

    def get_none_students_count(self, obj):
        return Attendance_studnet.objects.filter(tick=False).count()


class GroupDesignSerializer(ModelSerializer):
    student_list = SerializerMethodField()
    employees = SerializerMethodField()
    attendance = SerializerMethodField()
    room = CharField(source='room.name')
    amount = SerializerMethodField()

    class Meta:
        model = Groups
        fields = 'id', 'name', 'student_list', 'time', 'days', 'start_time', 'employees', 'room', 'attendance', 'amount'

    def get_employees(self, obj):
        return {
            "teacher": obj.employees.first_name + ' ' + obj.employees.last_name,
        }

    def get_student_list(self, obj):
        return Students.objects.filter(group=obj).values('first_name', 'last_name', 'phone_number')

    def get_attendance(self, obj):
        students = Students.objects.filter(group=obj)
        result = []

        for student in students:
            attendances = Attendance_studnet.objects.filter(student=student)
            for att in attendances:
                result.append({
                    "student_name": f"{student.first_name} {student.last_name}",
                    "date": att.date.strftime("%d/%m/%Y") if att.date else None,
                    "attendance": "Kelgan" if att.tick else "Kelmagan"
                })

        return result

    def get_amount(self, obj):
        return obj.course.amount


class GroupListSerializer(ModelSerializer):
    employees_first = CharField(source='employees.first_name')
    employees_last = CharField(source='employees.last_name')
    room = CharField(source='room.name')
    course = CharField(source='course.name')

    class Meta:
        model = Groups
        fields = '__all__'


class GroupCreateSerializer(ModelSerializer):
    employees = PrimaryKeyRelatedField(queryset=Employees.objects.all(), write_only=True)
    room = PrimaryKeyRelatedField(queryset=Rooms.objects.all(), write_only=True)
    course = PrimaryKeyRelatedField(queryset=Course.objects.all(), write_only=True)
    room_info = SerializerMethodField()
    employees_info = SerializerMethodField()
    course_info = SerializerMethodField()

    class Meta:
        model = Groups
        fields = (
            'course', 'course_info',
            'room', 'room_info',
            'employees', 'employees_info',
            'name', 'days', 'st_number',
            'start_time'
        )

    def get_employees_info(self, obj):
        return f"{obj.employees.first_name} {obj.employees.last_name}"

    def get_room_info(self, obj):
        return f"{obj.room.name}"

    def get_course_info(self, obj):
        return f"{obj.course.name}"


class StudentSerializer(ModelSerializer):
    class Meta:
        model = Students
        fields = '__all__'


class EmployeeSerializer(ModelSerializer):
    class Meta:
        model = Employees
        fields = '__all__'


class EmployeeProfileSerializer(ModelSerializer):
    student_count = SerializerMethodField()
    group_names = SerializerMethodField()

    class Meta:
        model = Employees
        fields = (
            'id', 'first_name', 'last_name', 'phone_number',
            'role', 'birthday', 'password', 'gender', 'branch',
            'images',
            'student_count', 'group_names',
        )

    def get_student_count(self, obj):
        return Students.objects.filter(group__employees=obj).count()

    def get_group_names(self, obj):
        groups = Groups.objects.filter(employees=obj).values_list('name', flat=True)
        return list(groups)


class EmployeeStorySerializer(ModelSerializer):
    group = SerializerMethodField()
    attendance = SerializerMethodField()
    paid = SerializerMethodField()

    class Meta:
        model = Employees
        fields = 'id', 'group', 'attendance', 'paid',  'first_name', 'last_name'

    def get_group(self, obj):
        groups = Groups.objects.filter(employees_id=obj.id).values_list('name', flat=True)
        return list(groups)

    def get_attendance(self, obj):
        att = Attendance_emplyoyee.objects.filter(tick=True).count()
        return att

    def get_paid(self, obj):
        total_paid = Paid_Employees.objects.filter(employees=obj).aggregate(sum=Sum('sum'))
        return total_paid


class EmployeeAttendanceSerializer(ModelSerializer):
    course = SerializerMethodField()
    attendance = SerializerMethodField()

    class Meta:
        model = Employees
        fields = 'id', 'course', 'attendance'

    def get_course(self, obj):
        course = Course.objects.filter(teacher=obj.id).values('name', flat=True)
        return course

    def get_attendance(self, obj):
        attendances = Attendance_emplyoyee.objects.filter(employees=obj)

        result = []
        for att in attendances:
            result.append({
                "date": att.date.strftime("%d/%m/%Y") if att.date else None,
                "attendance": "Kelgan" if att.tick else "Kelmagan"
            })

        return result


class RoomsSerializer(ModelSerializer):
    class Meta:
        model = Rooms
        fields = '__all__'


class StudentsSerializer(ModelSerializer):
    class Meta:
        model = Students
        fields = '__all__'


class FinanceSerializer(ModelSerializer):
    total_amount = SerializerMethodField()

    class Meta:
        model = Finance
        fields = 'name', 'date', 'receiver', 'amount', 'category', 'total_amount'

    def get_total_amount(self, obj):
        result = Finance.objects.aggregate(total=Sum('amount'))
        return result['total']


class StudentFullnameSerializer(ModelSerializer):
    class Meta:
        model = Students
        fields = 'id', 'first_name', 'last_name'


class CourseSerializer(ModelSerializer):
    # total_amount = SerializerMethodField()
    student_name = StudentFullnameSerializer(source='student', many=True)

    class Meta:
        model = Course
        fields = 'name', 'student_name'

    # def get_total_amount(self, obj):
    #     result = Finance.objects.aggregate(total=Sum('amount'))
    #     return result['total']


class CoursePiadSerializer(ModelSerializer):
    course_name = SerializerMethodField()
    student_fullname = SerializerMethodField()

    class Meta:
        model = Piad_Course
        fields = 'id', 'course_name', 'paid_date', 'student_fullname', 'paid'

    def get_course_name(self, obj):
        return obj.course.name

    def get_student_fullname(self, obj):
        return obj.student.first_name + ' ' + obj.student.last_name


class DebtorSerializer(ModelSerializer):
    student = PrimaryKeyRelatedField(queryset=Students.objects.all(), write_only=True)
    course = PrimaryKeyRelatedField(queryset=Course.objects.all(), write_only=True)
    student_info = SerializerMethodField(read_only=True)
    course_info = SerializerMethodField(read_only=True)

    class Meta:
        model = Debtors
        fields = ('id', 'student', 'student_info', 'course', 'course_info', 'comment')

    def get_student_info(self, obj):
        student = obj.student
        return {
            "id": student.id,
            "first_name": student.first_name,
            "phone_number": student.phone_number
        }

    def get_course_info(self, obj):
        return {"name": obj.course.name}
