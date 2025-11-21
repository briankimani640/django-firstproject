from django.db import models

# Create your models here.

'''
POST MODEL
1. Create a model - always use the singular notation : post
2. inherit from models package the .Model class : this will define your class as a db schema
3. observe oop rules
4. run the migration commands

'''
class Post(models.Model):
    # define the attributes which will be related to the columns
    title = models.CharField(max_length=100)
    body = models.TextField()

    # special class function that translates objects created from this blueprint as a string
    def __str__(self):
        return f"{self.title} : {self.body}"
