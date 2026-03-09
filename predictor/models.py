from django.db import models
from django.contrib.auth.models import User
# Create your models here.

# Prediction history
class Prediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    Glucose = models.FloatField()
    BMI = models.FloatField()
    Age = models.IntegerField()
    Insulin = models.FloatField()
    SkinThickness = models.FloatField()
    BloodPressure = models.FloatField()
    DiabetesPedigreeFunction = models.FloatField()
    Gender_Male = models.IntegerField()  # 0 = Female, 1 = Male
    Smoking_Yes = models.IntegerField()  # 0 = No, 1 = Yes
    PhysicalActivity_Low = models.IntegerField()
    PhysicalActivity_Moderate = models.IntegerField()
    DietType_Vegan = models.IntegerField()
    DietType_Vegetarian = models.IntegerField()
    FamilyHistory_Yes = models.IntegerField()

    result = models.CharField(max_length=20)  # "Diabetic" / "Not Diabetic"
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.result} ({self.created_at.strftime('%Y-%m-%d')})"


# User Profile
class Profile(models.Model):
    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, null=True)
    image = models.ImageField(upload_to="profiles/", blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"
