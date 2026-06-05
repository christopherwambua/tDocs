from django.db import models
from django.contrib.auth.models import User



# Create your models here.
class Notes(models.Model):
    title = models.CharField(max_length=50)
    content = models.TextField(max_length=1000)
    created = models.DateTimeField(auto_now=True)
    owner =models.ForeignKey("auth.User",related_name="notes",on_delete=models.CASCADE)
    
        #baadae
    shared=models.ManyToManyField("auth.User",related_name="shared_notes",null=True,blank=True)

    def __str__(self):
        return self.title