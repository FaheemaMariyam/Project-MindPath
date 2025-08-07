from django.db import models
from counsellor.models import Counsellor
# Create your models here.

class Activity(models.Model):
    activity_id = models.AutoField(primary_key=True)
    # counsellor_id = models.IntegerField()
    counsellor=models.ForeignKey(Counsellor,on_delete=models.CASCADE)
    activity_name = models.CharField(db_column='activity name', max_length=45)  # Field renamed to remove unsuitable characters.
    description = models.CharField(max_length=900)
    date = models.DateField()
    time = models.TimeField()

    class Meta:
        managed = False
        db_table = 'activity'

