from django.urls import path, include

from rest_framework.routers import DefaultRouter
from .api_views import GymViewSet

router = DefaultRouter ()

router.register(
'gym',
GymViewSet
)

urlpatterns = [
path('', include(router.urls) )
]