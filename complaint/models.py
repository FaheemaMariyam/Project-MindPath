from django.db import models
from student.models import Student
# Create your models here.

class Complaint(models.Model):
    complaint_id = models.AutoField(primary_key=True)
    complaint = models.CharField(max_length=300)
    reply = models.CharField(max_length=300)
    date = models.DateField()
    time = models.TimeField()
    # student_id = models.IntegerField()
    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    class Meta:
        managed = False
        db_table = 'complaint'

