from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class UserProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    email=models.EmailField(blank=True)
    phone=models.CharField(blank=True,max_length=10)
    profile_picture=models.ImageField(upload_to='profiles/',blank=True,null=True)

    def __str__(self):
        return self.user.username
