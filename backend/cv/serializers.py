from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from .models import Experience, Metric, Principle, Product, Profile


@extend_schema_field({"type": "array", "items": {"type": "string"}})
class LinesField(serializers.Field):
    def to_representation(self, value):
        return [line.strip() for line in value.splitlines() if line.strip()]


@extend_schema_field({"type": "array", "items": {"type": "string"}})
class CommaListField(serializers.Field):
    def to_representation(self, value):
        return [item.strip() for item in value.split(",") if item.strip()]


@extend_schema_field({"type": "array", "items": {"type": "string"}})
class ParagraphsField(serializers.Field):
    def to_representation(self, value):
        return [block.strip() for block in value.replace("\r\n", "\n").split("\n\n") if block.strip()]


class MetricSerializer(serializers.ModelSerializer):
    class Meta:
        model = Metric
        fields = ["value", "highlight", "label"]


class ExperienceSerializer(serializers.ModelSerializer):
    highlights = LinesField()
    tech = CommaListField()

    class Meta:
        model = Experience
        fields = ["id", "period", "role", "company", "summary", "highlights", "tech"]


class ProductSerializer(serializers.ModelSerializer):
    tech = CommaListField()
    bot_url = serializers.SerializerMethodField()
    repo_url = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ["id", "emoji", "name", "description", "how_built", "tech", "bot_username", "bot_url", "repo_url", "site", "is_live"]

    @extend_schema_field(OpenApiTypes.URI)
    def get_bot_url(self, obj):
        return obj.bot_url

    @extend_schema_field(OpenApiTypes.URI)
    def get_repo_url(self, obj):
        return obj.repo_url


class PrincipleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Principle
        fields = ["icon", "title", "text"]


class ProfileSerializer(serializers.ModelSerializer):
    about = ParagraphsField()
    metrics = MetricSerializer(many=True, read_only=True)
    experience = ExperienceSerializer(many=True, read_only=True)
    products = ProductSerializer(many=True, read_only=True)
    principles = PrincipleSerializer(many=True, read_only=True)

    class Meta:
        model = Profile
        fields = [
            "name", "role", "tagline", "status", "about", "photo",
            "telegram", "email", "github", "linkedin", "resume_url",
            "contact_title", "contact_text", "updated_at",
            "metrics", "experience", "products", "principles",
        ]
