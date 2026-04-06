from django.db import models
from datetime import datetime
# Create your models here.
class Customer(models.Model):
    image=models.ImageField(null=False,blank=False)
    C_name=models.CharField(max_length=100)
    phone_no=models.IntegerField()
    Email=models.EmailField()
    Address=models.TextField()
    order_date_time=models.DateTimeField(default=datetime.now,blank=True)
def __str__(self):
    return self.C_name