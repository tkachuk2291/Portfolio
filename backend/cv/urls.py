from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import ExperienceViewSet, ProductViewSet, ProfileView

router = DefaultRouter()
router.register("experience", ExperienceViewSet, basename="experience")
router.register("products", ProductViewSet, basename="product")

urlpatterns = [path("profile/", ProfileView.as_view(), name="profile"), *router.urls]
