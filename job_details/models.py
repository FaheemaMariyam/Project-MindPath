from django.db import models
from careerguide.models import Careerguide

# Create your models here.
class JobDetails(models.Model):
    job_details_id = models.AutoField(db_column='job details_id', primary_key=True)  # Field renamed to remove unsuitable characters.
    job_name = models.CharField(db_column='job name', max_length=45)  # Field renamed to remove unsuitable characters.
    description = models.CharField(max_length=700)
    department = models.CharField(max_length=45)
    place = models.CharField(max_length=45)
    salary = models.CharField(max_length=45)

    qualification = models.CharField(max_length=45)
    phone = models.CharField(max_length=45)

    email = models.CharField(max_length=45)
    # careerguide_id = models.CharField(max_length=45)
    careerguide= models.ForeignKey(Careerguide, on_delete=models.CASCADE)

    class Meta:
        managed = False
        db_table = 'job_details'
