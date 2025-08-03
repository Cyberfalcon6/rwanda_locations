from django.db import models
from django.utils import timezone
class Province(models.Model):
    name = models.CharField(max_length=20)
    code = models.CharField(max_length=7)
    def __str__(self):
        return self.name
class District(models.Model):
    name = models.CharField(max_length=20)
    province = models.ForeignKey(Province, on_delete=models.CASCADE)
    def __str__(self):
        return self.name
class Sector(models.Model):
    name = models.CharField(max_length=30)
    district = models.ForeignKey(District, on_delete=models.CASCADE)
    def __str__(self):
        return self.name
class Cell(models.Model):
    name = models.CharField(max_length=40)
    sector = models.ForeignKey(Sector, on_delete=models.CASCADE)
    def __str__(self):
        return self.name
class Village(models.Model):
    name = models.CharField(max_length=40)
    cell = models.ForeignKey(Cell, on_delete=models.CASCADE)
    def __str__(self):
        return self.name
class dbConfigurations(models.Model):
    status = models.CharField(max_length=30)
    init_time = models.DateTimeField(default=timezone.now)