from django.db import models
from student.models import Student
# Create your models here.
class Review(models.Model):
    review_id = models.AutoField(primary_key=True)
    # student_id = models.CharField(max_length=45)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    review = models.CharField(max_length=900)
    date = models.DateField()
    time = models.TimeField()

    class Meta:
        managed = False
        db_table = 'review'

