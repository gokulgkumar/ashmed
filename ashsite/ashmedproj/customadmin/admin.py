from django.contrib import admin
from ashmedapp.models import Products

from django.contrib import admin
from ashmedapp.models import Products, Carousel, ContactDetails, Offer, SocialMedia, NewsletterSubscriber

# Use the @admin.register decorator for a clean way to register models
@admin.register(Products)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock', 'inoffer', 'newofferprice')
    list_filter = ('category', 'inoffer')
    search_fields = ('name',)

@admin.register(ContactDetails)
class ContactDetailsAdmin(admin.ModelAdmin):
    list_display = ('address1', 'phone', 'country')

@admin.register(SocialMedia)
class SocialMediaAdmin(admin.ModelAdmin):
    list_display = ('instagram', 'facebook', 'activation')

@admin.register(Carousel)
class CarouselAdmin(admin.ModelAdmin):
    list_display = ('id', 'image')

@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ('title',)

@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'consented_at')