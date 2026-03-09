# predictor/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from django.conf import settings
from django.contrib.auth import login
from .forms import DiabetesInputForm
from .models import Prediction, Profile
from django.contrib.auth import update_session_auth_hash

import joblib
import pandas as pd
import os

# Load the model with a safe, absolute path
MODEL_PATH = os.path.join(settings.BASE_DIR, 'predictor', 'diabetes_pipeline.pkl')
pipeline = joblib.load(MODEL_PATH)


# --------- STATIC PAGES ----------
def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')


# --------- AUTHENTICATION ----------
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)  # create empty profile
            login(request, user)  # log them in immediately
            messages.success(request, "Account created successfully!")
            return redirect('home')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


# --------- DIABETES PREDICTION ----------
@login_required
def diabetes_predict(request):
    prediction_label = None
    if request.method == "POST":
        form = DiabetesInputForm(request.POST)
        if form.is_valid():
            input_data = pd.DataFrame([form.cleaned_data])

            # Ensure numeric values
            input_data = input_data.apply(pd.to_numeric, errors='coerce')

            # Predict
            prediction = pipeline.predict(input_data)
            prediction_label = "Diabetic" if prediction[0] == 1 else "Not Diabetic"

            # Save to database
            Prediction.objects.create(
                user=request.user,
                **form.cleaned_data,
                result=prediction_label
            )
            messages.success(request, "Prediction saved in your history!")
        else:
            messages.error(request, "Please correct the form errors.")
    else:
        form = DiabetesInputForm()

    return render(request, "diabetes_form.html", {"form": form, "prediction": prediction_label})


# --------- HISTORY ----------
@login_required
def history(request):
    records = Prediction.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "history.html", {"records": records})


# --------- PROFILE ----------
@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        # Update User model
        request.user.username = request.POST.get("username")
        request.user.email = request.POST.get("email")
        request.user.save()

        # Update Profile model
        profile.gender = request.POST.get("gender")
        profile.phone = request.POST.get("phone")
        request.user.username = request.POST.get("username")
        request.user.email = request.POST.get("email")

        if "image" in request.FILES:
            profile.image = request.FILES["image"]

        profile.save()
        messages.success(request, "Profile updated successfully!")
        return redirect("profile")

    return render(request, "profile.html", {"profile": profile})

@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # keep logged in
            messages.success(request, 'Your password was successfully updated!')
            return redirect('profile')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'password_change.html', {'form': form})
