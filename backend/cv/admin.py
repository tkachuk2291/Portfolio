from django.contrib import admin

from .models import Experience, Metric, Principle, Product, Profile


class MetricInline(admin.TabularInline):
    model = Metric
    extra = 0


class PrincipleInline(admin.TabularInline):
    model = Principle
    extra = 0


class ExperienceInline(admin.StackedInline):
    model = Experience
    extra = 0


class ProductInline(admin.StackedInline):
    model = Product
    extra = 0


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ["name", "role", "updated_at"]
    inlines = [MetricInline, ExperienceInline, ProductInline, PrincipleInline]
    fieldsets = [
        (None, {"fields": ["name", "role", "tagline", "status", "photo"]}),
        ("About", {"fields": ["about"]}),
        ("Contacts", {"fields": ["telegram", "email", "github", "linkedin", "resume_url"]}),
        ("Contact block", {"fields": ["contact_title", "contact_text"]}),
    ]

    def has_add_permission(self, request):
        return not Profile.objects.exists()
