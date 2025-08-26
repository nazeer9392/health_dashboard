from django.db import models

# Create your models here.
class NavLink(models.Model):
    name = models.CharField(max_length=255)
    icon=models.CharField(max_length=50)

    def __str__(self):
        return self.name
class HealthStatus(models.Model):
    name = models.CharField(max_length=255)
    status=models.CharField(max_length=50,choices=[('good','Good'),('bad','Bad')])
    date=models.CharField(max_length=50)
    def __str__(self):
        return self.name
    
class Appointment(models.Model):
    day=models.CharField(max_length=50)
    title=models.CharField(max_length=150)
    time=models.CharField(max_length=50)
    type=models.CharField(max_length=50)
    def __str__(self):
        return self.title