from django.db import models
from careerguide.models import Careerguide
# Create your models here.

class CareerWorkshop(models.Model):
    career_workshop_id = models.AutoField(db_column='career workshop_id', primary_key=True)  # Field renamed to remove unsuitable characters.
    careeer_workshop_name = models.CharField(db_column='careeer workshop name', max_length=45)  # Field renamed to remove unsuitable characters.
    description = models.CharField(max_length=700)
    # careerguide_id = models.IntegerField()
    careerguide = models.ForeignKey(Careerguide, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    phone = models.CharField(max_length=20)

    email = models.CharField(max_length=45)
    link = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'career_workshop'

