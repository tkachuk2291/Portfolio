from django.db.models import Prefetch
from django.shortcuts import get_object_or_404
from rest_framework import generics, viewsets

from .models import Experience, Product, Profile
from .serializers import ExperienceSerializer, ProductSerializer, ProfileSerializer


class ProfileView(generics.RetrieveAPIView):
    serializer_class = ProfileSerializer

    def get_object(self):
        queryset = Profile.objects.prefetch_related(
            "metrics",
            "experience",
            "principles",
            Prefetch("products", queryset=Product.objects.select_related("profile")),
        ).order_by("id")
        return get_object_or_404(queryset[:1])


class ExperienceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Experience.objects.all()
    serializer_class = ExperienceSerializer


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Product.objects.select_related("profile")
    serializer_class = ProductSerializer
