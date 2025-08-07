from django.db import models
from student.models import Student
from counsellor.models import Counsellor
from schedule.models import Schedule

# Create your models here.


class Appointment(models.Model):
    appointment_id = models.AutoField(primary_key=True)
    # student_id = models.IntegerField()
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    # counsellor_id = models.IntegerField()
    counsellor = models.ForeignKey(Counsellor, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=45)
    # schedule_id = models.IntegerField()
    schedule = models.ForeignKey(Schedule, on_delete=models.CASCADE)
    type = models.CharField(max_length=45)
    slot = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'appointment'
