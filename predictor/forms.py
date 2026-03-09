# predictor/forms.py
from django import forms

class DiabetesInputForm(forms.Form):
    # Use FloatField to avoid Decimal -> float issues
    Glucose = forms.FloatField(min_value=70, max_value=200)
    BMI = forms.FloatField(min_value=18.0, max_value=50.0)
    Age = forms.IntegerField(min_value=18, max_value=89)
    Insulin = forms.FloatField(min_value=15, max_value=276)
    SkinThickness = forms.IntegerField(min_value=7, max_value=99)
    BloodPressure = forms.IntegerField(min_value=50, max_value=120)
    DiabetesPedigreeFunction = forms.FloatField(min_value=0.1, max_value=2.5) 

    # Use TypedChoiceField so cleaned_data returns int, not string
    Gender_Male = forms.TypedChoiceField(choices=[(0, "Female"), (1, "Male")], coerce=int)
    Smoking_Yes = forms.TypedChoiceField(choices=[(0, "No"), (1, "Yes")], coerce=int)
    PhysicalActivity_Low = forms.TypedChoiceField(choices=[(0, "No"), (1, "Yes")], coerce=int)
    PhysicalActivity_Moderate = forms.TypedChoiceField(choices=[(0, "No"), (1, "Yes")], coerce=int)
    DietType_Vegan = forms.TypedChoiceField(choices=[(0, "No"), (1, "Yes")], coerce=int)
    DietType_Vegetarian = forms.TypedChoiceField(choices=[(0, "No"), (1, "Yes")], coerce=int)
    FamilyHistory_Yes = forms.TypedChoiceField(choices=[(0, "No"), (1, "Yes")], coerce=int)
