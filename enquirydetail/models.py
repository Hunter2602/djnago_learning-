from django.db import models


class EnquiryDetail(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    website = models.URLField(blank=True)
    message = models.TextField()
    image = models.ImageField(upload_to='enquiry_images/', blank=True, null=True)

# Create your models here.
