from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import (
    UserViewSet,
    TeacherViewSet,
    StudentViewSet,
    CourseViewSet,
    CourseEnrollmentViewSet,
    AttendanceViewSet,
    HomeworkViewSet,
    HomeworkSubmissionViewSet,
    FinanceRecordViewSet,
    ProductViewSet,
    OrderViewSet,
    PointRecordViewSet
)


router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'teachers', TeacherViewSet)
router.register(r'students', StudentViewSet)
router.register(r'courses', CourseViewSet)
router.register(r'enrollments', CourseEnrollmentViewSet)
router.register(r'attendances', AttendanceViewSet)
router.register(r'homeworks', HomeworkViewSet)
router.register(r'submissions', HomeworkSubmissionViewSet)
router.register(r'finance', FinanceRecordViewSet)
router.register(r'products', ProductViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'points', PointRecordViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
