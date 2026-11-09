from django.db import models

class TimeStampedModel(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True

class Oluvchi(TimeStampedModel):
    yosh1 = models.PositiveIntegerField(null=True, blank=True)
    yosh2 = models.CharField(null=True, blank=True)
    yosh3= models.TextField(null=True, blank=True)
    yosh4 = models.EmailField(null=True, blank=True)
    yosh5 = models.URLField(null=True, blank=True)
    yosh6 = models.IntegerField(null=True, blank=True)
    yosh7 = models.FloatField(null=True, blank=True)
    yosh8 = models.DecimalField(null=True, blank=True)
    yosh9 = models.DateField(null=True, blank=True)
    yosh10 = models.TimeField(null=True, blank=True)
    yosh11 = models.DateTimeField(null=True, blank=True)
    yosh12 = models.DurationField(null=True, blank=True)
    yosh13 = models.BooleanField(null=True, blank=True)
    yosh14 = models.FileField(null=True, blank=True)