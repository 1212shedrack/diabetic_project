from django.contrib import admin

# Register your models here.

from .models import Prediction, Profile


@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ("user", "Glucose", "BMI", "Age", "BloodPressure", "result", "created_at")
    list_filter = ("result", "created_at")
    search_fields = ("user__username", "Glucose", "BMI")


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "gender", "phone", "image")
    search_fields = ("user__username", "phone")
