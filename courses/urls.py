from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet, instructor_list_create

router = DefaultRouter()
router.register(r'courses', CourseViewSet, basename='course')

urlpatterns = [
    path('instructors/', instructor_list_create),
    path('', include(router.urls)),
]
