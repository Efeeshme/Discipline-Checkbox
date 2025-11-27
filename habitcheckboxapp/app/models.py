from django.db import models


# Create your models here.

class Habits(models.Model):
    Obligation = models.CharField(db_column="obligation",max_length=100,blank=False)
    Status = models.CharField(db_column="status",max_length=50,blank=False)

    def __str__(self):
        return self.Obligation

   
    
    

    



