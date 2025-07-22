from django.db import models

# Create your models here.
class Products(models.Model):
    name=models.CharField(max_length=30, blank=True)
    price=models.DecimalField(blank=True,max_digits=10,decimal_places=2)
    stock=models.DecimalField(blank=True,max_digits=10,decimal_places=2)
    category=models.CharField(max_length=30, blank=True)
    productimage=models.ImageField(upload_to="product_images/", null=True)
    inoffer=models.BooleanField(default=0)
    newofferprice=models.DecimalField(blank=True,max_digits=10,decimal_places=2,default=0)

class Carousel(models.Model):
    image=models.ImageField(upload_to="carouselimages/", null=True)
    def save(self, *args, **kwargs):
        Carousel.objects.all().delete()
        super(Carousel, self).save(*args, **kwargs)
    # Delete existing entry (ensure only one image stored)
    

class ContactDetails(models.Model):
    address1= models.CharField(max_length=30, blank=True)
    address2= models.CharField(max_length=30, blank=True)
    eircode= models.CharField(max_length=30, blank=True)
    country= models.CharField(max_length=30, blank=True)
    phone= models.IntegerField(blank=True)

class Offer(models.Model):
    title= models.CharField(max_length=30, blank=True)

class SocialMedia(models.Model):
    instagram= models.CharField(max_length=300, default=0)
    facebook= models.CharField(max_length=300, blank=True)
    activation = models.IntegerField(default=0, null=False, blank=False)

class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    consented_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
   
