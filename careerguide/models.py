from django.db import models

# Create your models here.

class Careerguide(models.Model):
    careerguide_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=45)
    qualification = models.CharField(max_length=45)
    place = models.CharField(max_length=45)
    gender= models.CharField(max_length=45)
    age = models.IntegerField()
    email = models.CharField(max_length=45)
    phone = models.CharField(max_length=20)

    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)
    experience = models.CharField(max_length=20)
    status = models.CharField(max_length=45)
    certificate = models.CharField(max_length=450)


    class Meta:
        managed = False
        db_table = 'careerguide'

