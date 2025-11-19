from drf_spectacular.utils import extend_schema
from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveAPIView
from rest_framework.mixins import ListModelMixin, CreateModelMixin, DestroyModelMixin
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet, GenericViewSet
from apps.models import Employees, Groups, Rooms, Finance, Students, Course, Debtors, Piad_Course
from apps.serializers import GroupListSerializer, EmployeeSerializer, EmployeeProfileSerializer, DashboardSerializer, \
    GroupDesignSerializer, EmployeeStorySerializer, EmployeeAttendanceSerializer, RoomsSerializer, StudentsSerializer, \
    FinanceSerializer, CourseSerializer, DebtorSerializer, GroupCreateSerializer, CoursePiadSerializer


@extend_schema(tags=['Dashboard'])
class DashboardApiView(APIView):
    def get(self, request):
        serializer = DashboardSerializer(instance={})
        return Response(serializer.data)


@extend_schema(tags=['Groups'])
class GroupListApiView(ListAPIView):
    queryset = Groups.objects.all()
    serializer_class = GroupListSerializer


@extend_schema(tags=['Groups'])
class WebdesignApiView(ListAPIView):
    queryset = Groups.objects.all()
    serializer_class = GroupDesignSerializer


@extend_schema(tags=['Groups'])
class CreateGroupApiView(CreateAPIView):
    queryset = Groups.objects.all()
    serializer_class = GroupCreateSerializer


@extend_schema(tags=['Employees'])
class EmployeeListApiView(ModelViewSet):
    queryset = Employees.objects.all()
    serializer_class = EmployeeSerializer


@extend_schema(tags=['Employees'])
class EmployeesProfileApiView(RetrieveAPIView):
    queryset = Employees.objects.all()
    serializer_class = EmployeeProfileSerializer


@extend_schema(tags=['Employees'])
class EmployeeStoryListApiView(RetrieveAPIView):
    queryset = Employees.objects.all()
    serializer_class = EmployeeStorySerializer


@extend_schema(tags=['Employees'])
class EmployeeAttendanceApiView(RetrieveAPIView):
    queryset = Employees.objects.all()
    serializer_class = EmployeeAttendanceSerializer


@extend_schema(tags=['Rooms'])
class RoomsApiView(ModelViewSet):
    queryset = Rooms.objects.all()
    serializer_class = RoomsSerializer


@extend_schema(tags=['Student'])
class StudentListCreateViewSet(ListModelMixin, CreateModelMixin, GenericViewSet):
    queryset = Students.objects.all()
    serializer_class = StudentsSerializer


@extend_schema(tags=['Finance'])
class FinanceListCreateViewSet(ListModelMixin, CreateModelMixin, GenericViewSet):
    queryset = Finance.objects.all()
    serializer_class = FinanceSerializer


@extend_schema(tags=['Course'])
class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer


@extend_schema(tags=['Course'])
class CoursePiadViewSet(ListAPIView):
    queryset = Piad_Course.objects.all()
    serializer_class = CoursePiadSerializer


@extend_schema(tags=['Debtors'])
class DebtorListCreateDeleteViewSet(ListModelMixin, DestroyModelMixin, CreateModelMixin, GenericViewSet):
    queryset = Debtors.objects.all()
    serializer_class = DebtorSerializer
