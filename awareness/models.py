from django.db import models
from counsellor.models import Counsellor
# Create your models here.

class Awareness(models.Model):
    awareness_id = models.AutoField(primary_key=True)
    # counsellor_id = models.IntegerField()
    counsellor = models.ForeignKey(Counsellor, on_delete=models.CASCADE)
    awareness_name = models.CharField(db_column='awareness name', max_length=45)  # Field renamed to remove unsuitable characters.
    description = models.CharField(max_length=700)

    class Meta:
        managed = False
        db_table = 'awareness'
