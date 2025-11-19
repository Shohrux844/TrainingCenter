from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.views import DashboardApiView, GroupListApiView, WebdesignApiView, CreateGroupApiView, EmployeeListApiView, \
    EmployeeStoryListApiView, EmployeesProfileApiView, EmployeeAttendanceApiView, RoomsApiView, \
    StudentListCreateViewSet, FinanceListCreateViewSet, CourseViewSet, DebtorListCreateDeleteViewSet, CoursePiadViewSet

employee_router = DefaultRouter()
employee_router.register(r'', EmployeeListApiView, basename='employees')

room_router = DefaultRouter()
room_router.register(r'', RoomsApiView, basename='rooms')

student_router = DefaultRouter()
student_router.register(r'', StudentListCreateViewSet, basename='students')

finance_router = DefaultRouter()
finance_router.register(r'', FinanceListCreateViewSet, basename='finances')

course_router = DefaultRouter()
course_router.register(r'', CourseViewSet, basename='courses')

debtor_router = DefaultRouter()
debtor_router.register(r'', DebtorListCreateDeleteViewSet, basename='debtors')

group_router = DefaultRouter()
group_router.register(r'', GroupListApiView, basename='groups')

urlpatterns = [
    path('dashboard/deteail', DashboardApiView.as_view(), name='home'),
    path('groups/', GroupListApiView.as_view(), name='groups'),
    path('groups/webdesign/', WebdesignApiView.as_view(), name='webdesign'),
    path('groups/creat', CreateGroupApiView.as_view(), name='webdesign'),
    path('employees/profile/<int:pk>', EmployeesProfileApiView.as_view(), name='employee-profile'),
    path('employess/story/<int:pk>', EmployeeStoryListApiView.as_view(), name='employees-story'),
    path('employess/attendence/<int:pk>', EmployeeAttendanceApiView.as_view(), name='employees-attendence'),
    path('coursepaid', CoursePiadViewSet.as_view(), name='paid'),

    path('employees/', include(employee_router.urls)),
    path('rooms/', include(room_router.urls)),
    path('students/', include(student_router.urls)),
    path('finances/', include(finance_router.urls)),
    path('courses/', include(course_router.urls)),
    path('debtors/', include(debtor_router.urls)),
]
