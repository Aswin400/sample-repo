from django.db import models


class Product(models.Model) : 
    username = models.CharField(null = False,default='cfehome')
    title = models.CharField(null = False , default= None , max_length= 150 )
    content = models.CharField(null = True , default = 'No content asign' , max_length=1000)
    price = models.IntegerField(null = True , default = 1)
    