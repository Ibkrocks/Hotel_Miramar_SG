from django.db import models

from django.contrib.auth.models import AbstractUser


# Create your models here.

# Field for Customer details

class Customer(AbstractUser):
    
    email = models.EmailField(unique=True)
    
    
    def _str_(self):
        return self.username
    # Add other fields for customer details
    
    
class ContactForm(models.Model):
  name = models.CharField(max_length=255)
  email = models.EmailField()
  subject = models.CharField(max_length=255)
  message = models.TextField()

