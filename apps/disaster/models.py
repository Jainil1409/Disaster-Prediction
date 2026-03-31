from django.db import models
from django.contrib.auth.models import User
import json


class DisasterDataset(models.Model):
    """Model for storing disaster datasets"""
    DISASTER_TYPES = [
        ('earthquake', 'Earthquake'),
        ('flood', 'Flood'),
        ('cyclone', 'Cyclone'),
    ]
    
    name = models.CharField(max_length=255, unique=True)
    disaster_type = models.CharField(max_length=20, choices=DISASTER_TYPES)
    file = models.FileField(upload_to='datasets/', null=True, blank=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    magnitude = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['disaster_type']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.disaster_type}"


class TrainedModel(models.Model):
    """Model for storing trained ML models"""
    MODEL_TYPES = [
        ('classification', 'Classification'),
        ('regression', 'Regression'),
    ]
    
    name = models.CharField(max_length=255, unique=True)
    model_type = models.CharField(max_length=20, choices=MODEL_TYPES)
    file = models.FileField(upload_to='models/')
    scaler_file = models.FileField(upload_to='models/', null=True, blank=True)
    algorithm_name = models.CharField(max_length=100)
    accuracy = models.FloatField(null=True, blank=True)
    f1_score = models.FloatField(null=True, blank=True)
    r2_score = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['model_type', 'is_active']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.algorithm_name})"


class Prediction(models.Model):
    """Model for storing disaster predictions"""
    RISK_LEVELS = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]
    
    disaster_type = models.CharField(max_length=20)
    latitude = models.FloatField()
    longitude = models.FloatField()
    depth = models.FloatField(null=True, blank=True)
    magnitude = models.FloatField()
    risk_level = models.CharField(max_length=20, choices=RISK_LEVELS)
    model_used = models.ForeignKey(TrainedModel, on_delete=models.SET_NULL, null=True, blank=True)
    confidence = models.FloatField(default=0.0)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['disaster_type']),
            models.Index(fields=['risk_level']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"Prediction: {self.disaster_type} at ({self.latitude}, {self.longitude})"


class DomainModel(models.Model):
    """Model for earthquake/disaster data records"""
    DISASTER_TYPES = [
        ('earthquake', 'Earthquake'),
        ('flood', 'Flood'),
        ('cyclone', 'Cyclone'),
    ]
    
    disaster_type = models.CharField(max_length=20, choices=DISASTER_TYPES)
    latitude = models.FloatField()
    longitude = models.FloatField()
    magnitude = models.FloatField()
    date = models.DateField(null=True, blank=True)
    time = models.TimeField(null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    country = models.CharField(max_length=255, null=True, blank=True)
    depth = models.FloatField(null=True, blank=True)
    
    class Meta:
        verbose_name_plural = "Domain Models"
        ordering = ['-date']
        indexes = [
            models.Index(fields=['disaster_type']),
            models.Index(fields=['date']),
        ]
    
    def __str__(self):
        return f"{self.disaster_type} - {self.location} ({self.magnitude})"


class Report(models.Model):
    """Model for storing generated reports"""
    title = models.CharField(max_length=255)
    prediction = models.ForeignKey(Prediction, on_delete=models.CASCADE, related_name='reports')
    report_file = models.FileField(upload_to='reports/')
    generated_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-generated_at']
    
    def __str__(self):
        return self.title
