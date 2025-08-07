from django.db import models

# Create your models here.


class Chat2(models.Model):
    chat2_id = models.AutoField(primary_key=True)
    message = models.CharField(max_length=300)
    counsellor_id = models.IntegerField()
    student_id = models.IntegerField()
    sendertype = models.CharField(max_length=30)
    rectype = models.CharField(max_length=30)

    class Meta:
        managed = False
        db_table = 'chat2'
