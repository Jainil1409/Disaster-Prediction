from django import forms
from apps.disaster.models import Prediction, DomainModel


class PredictionForm(forms.ModelForm):
    """Form for making disaster predictions"""
    
    disaster_type = forms.ChoiceField(
        choices=DomainModel.DISASTER_TYPES,
        widget=forms.Select(attrs={
            'class': 'form-control',
            'id': 'disaster_type'
        })
    )

    class Meta:
        model = Prediction
        fields = ['disaster_type', 'latitude', 'longitude', 'depth', 'magnitude']
        widgets = {
            
            'latitude': forms.NumberInput(attrs={
                'class': 'form-control',
                'id': 'latitude',
                'placeholder': 'Enter latitude (-90 to 90)',
                'step': '0.0001'
            }),
            'longitude': forms.NumberInput(attrs={
                'class': 'form-control',
                'id': 'longitude',
                'placeholder': 'Enter longitude (-180 to 180)',
                'step': '0.0001'
            }),
            'depth': forms.NumberInput(attrs={
                'class': 'form-control',
                'id': 'depth',
                'placeholder': 'Enter depth (e.g. 10.5)',
                'step': '0.1'
            }),
            'magnitude': forms.NumberInput(attrs={
                'class': 'form-control',
                'id': 'magnitude',
                'placeholder': 'Enter magnitude (1.0-9.0)',
                'step': '0.1'
            }),
        }


class MapFilterForm(forms.Form):
    """Form for filtering earthquake history"""
    DISASTER_CHOICES = [('', 'All Types')] + list(DomainModel.DISASTER_TYPES)
    
    disaster_type = forms.ChoiceField(
        choices=DISASTER_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    min_magnitude = forms.FloatField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Min Magnitude',
            'step': '0.1'
        })
    )
    max_magnitude = forms.FloatField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Max Magnitude',
            'step': '0.1'
        })
    )


class ModelTrainingForm(forms.Form):
    """Form for training ML models"""
    ALGORITHM_CHOICES = [
        ('random_forest', 'Random Forest'),
        ('svm', 'Support Vector Machine'),
        ('logistic_regression', 'Logistic Regression'),
        ('gradient_boosting', 'Gradient Boosting'),
        ('xgboost', 'XGBoost'),
    ]
    
    algorithm = forms.ChoiceField(
        choices=ALGORITHM_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    test_size = forms.FloatField(
        initial=0.2,
        min_value=0.1,
        max_value=0.5,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'step': '0.05'
        })
    )
    quick_mode = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
