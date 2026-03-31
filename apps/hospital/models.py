from django.db import models


class Hospital(models.Model):
    """Model for hospital information"""
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=500)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=20, null=True, blank=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    phone = models.CharField(max_length=20, null=True, blank=True)
    beds = models.IntegerField(null=True, blank=True)
    helipad = models.BooleanField(default=False)
    facilities = models.JSONField(default=list, null=True, blank=True)
    
    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['city']),
            models.Index(fields=['state']),
        ]
    
    def __str__(self):
        return self.name
    
    def get_facilities_list(self):
        """Get list of facilities"""
        if isinstance(self.facilities, list):
            return self.facilities
        return []


class HospitalCapacity(models.Model):
    """Model for tracking hospital capacity during emergencies"""
    hospital = models.OneToOneField(Hospital, on_delete=models.CASCADE, related_name='capacity')
    total_beds = models.IntegerField()
    available_beds = models.IntegerField()
    occupied_beds = models.IntegerField()
    critical_beds = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Hospital Capacities"
    
    def __str__(self):
        return f"Capacity: {self.hospital.name}"
    
    def get_occupancy_rate(self):
        """Calculate occupancy rate percentage"""
        if self.total_beds == 0:
            return 0
        return (self.occupied_beds / self.total_beds) * 100
