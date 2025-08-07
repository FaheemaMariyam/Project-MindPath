from django.db import models
from careerguide.models import Careerguide
# Create your models here.
class Programs(models.Model):
    program_id = models.AutoField(primary_key=True)
    program_name = models.CharField(db_column='program name', max_length=45)  # Field renamed to remove unsuitable characters.
    description = models.CharField(max_length=800)
    date = models.DateField()
    time = models.TimeField()
    phone = models.CharField(max_length=20)
    email = models.CharField(max_length=45)
    link = models.CharField(max_length=45)

    # careerguide_id = models.IntegerField()
    careerguide = models.ForeignKey(Careerguide, on_delete=models.CASCADE)

    class Meta:
        managed = False
        db_table = 'programs'
