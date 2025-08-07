from django.db import models
from student.models import Student
from careerguide.models import Careerguide
# Create your models here.
class Suggestion(models.Model):
    suggestion_id = models.AutoField(primary_key=True)
    # student_id = models.IntegerField()
    student= models.ForeignKey(Student, on_delete=models.CASCADE)
    suggestion = models.CharField(max_length=100)
    # careerguide_id = models.IntegerField()
    careerguide= models.ForeignKey(Careerguide, on_delete=models.CASCADE)
    class Meta:
        managed = False
        db_table = 'suggestion'
