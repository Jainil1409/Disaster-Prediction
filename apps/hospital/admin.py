from django.contrib import admin
from apps.hospital.models import Hospital, HospitalCapacity


@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'state', 'latitude', 'longitude', 'beds']
    list_filter = ['city', 'state']
    search_fields = ['name', 'address', 'city']
    ordering = ['name']


@admin.register(HospitalCapacity)
class HospitalCapacityAdmin(admin.ModelAdmin):
    list_display = ['hospital', 'total_beds', 'available_beds', 'occupied_beds', 'updated_at']
    list_filter = ['updated_at']
    search_fields = ['hospital__name']
    ordering = ['-updated_at']
    readonly_fields = ['updated_at']
