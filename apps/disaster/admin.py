from django.contrib import admin
from apps.disaster.models import Prediction, TrainedModel, DomainModel, Report, DisasterDataset


@admin.register(DisasterDataset)
class DisasterDatasetAdmin(admin.ModelAdmin):
    list_display = ['name', 'disaster_type', 'magnitude', 'created_at']
    list_filter = ['disaster_type', 'created_at']
    search_fields = ['name', 'disaster_type']
    ordering = ['-created_at']


@admin.register(TrainedModel)
class TrainedModelAdmin(admin.ModelAdmin):
    list_display = ['name', 'model_type', 'algorithm_name', 'accuracy', 'is_active', 'created_at']
    list_filter = ['model_type', 'is_active', 'created_at']
    search_fields = ['name', 'algorithm_name']
    ordering = ['-created_at']
    readonly_fields = ['created_at']


@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ['disaster_type', 'latitude', 'longitude', 'magnitude', 'risk_level', 'created_at']
    list_filter = ['disaster_type', 'risk_level', 'created_at']
    search_fields = ['location']
    ordering = ['-created_at']
    readonly_fields = ['created_at']


@admin.register(DomainModel)
class DomainModelAdmin(admin.ModelAdmin):
    list_display = ['disaster_type', 'location', 'magnitude', 'date']
    list_filter = ['disaster_type', 'date']
    search_fields = ['location', 'country']
    ordering = ['-date']


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ['title', 'prediction', 'generated_at']
    list_filter = ['generated_at']
    search_fields = ['title']
    ordering = ['-generated_at']
    readonly_fields = ['generated_at']
