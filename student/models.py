from django.db import models

# Create your models here.
class Student(models.Model):
    student_id = models.AutoField(primary_key=True)
    student_name = models.CharField(db_column='student name', max_length=45)  # Field renamed to remove unsuitable characters.
    date_of_birth = models.DateField(db_column='date of birth')  # Field renamed to remove unsuitable characters.
    phone = models.CharField(max_length=23)
    email = models.CharField(max_length=45)
    address = models.CharField(max_length=450)
    place = models.CharField(max_length=45)
    pin = models.CharField(max_length=10)

    gender = models.CharField(max_length=45)
    enrollment_date = models.DateField(db_column='enrollment date')  # Field renamed to remove unsuitable characters.
    qualification = models.CharField(max_length=45)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'student'
