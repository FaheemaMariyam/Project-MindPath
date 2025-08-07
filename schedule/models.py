from django.db import models
from careerguide.models import Careerguide
from counsellor.models import Counsellor
# Create your models here.
class Schedule(models.Model):
    schedule_id = models.AutoField(primary_key=True)
    # counsellor_id = models.IntegerField()
    counsellor= models.ForeignKey(Counsellor, on_delete=models.CASCADE)
    date = models.DateField()
    # time = models.TimeField()
    time = models.CharField(max_length=25)
    phone = models.CharField(max_length=20)
    # careerguide_id = models.IntegerField()
    careerguide = models.ForeignKey(Careerguide, on_delete=models.CASCADE)
    type = models.CharField(max_length=45, blank=True, null=True)



    class Meta:
        managed = False
        db_table = 'schedule'
