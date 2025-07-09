from django.shortcuts import render, redirect
from .models import ContactDetails,Products,Carousel,SocialMedia, Offer
from datetime import datetime
# Create your views here.
def homePage(request):
    contacts=ContactDetails.objects.all()
    print(contacts,'ccc')
    carousel=Carousel.objects.all()
    
    currentyr=datetime.now().year
    sm=SocialMedia.objects.all()
    return render(request,'index.html',{'c':contacts,'car':carousel,'currentyr':currentyr,'sm':sm})

def productview(request,name):
    if 'cakes'== name:
        category='Cakes'
        products=Products.objects.filter(category='cakes')
        contacts=ContactDetails.objects.all()
        currentyr=datetime.now().year
        sm=SocialMedia.objects.all()
        return render(request,'productsview.html',{'p':products,'c':contacts,'cat':category,'currentyr':currentyr,'sm':sm})
    elif 'cookies'== name:
        category='Cookies'
        products=Products.objects.filter(category='cookies')
        contacts=ContactDetails.objects.all()
        currentyr=datetime.now().year
        sm=SocialMedia.objects.all()
        return render(request,'productsview.html',{'p':products,'c':contacts,'cat':category,'currentyr':currentyr,'sm':sm})
    elif 'drinks'== name:
        category='Drinks'
        products=Products.objects.filter(category='drinks')
        contacts=ContactDetails.objects.all()
        currentyr=datetime.now().year
        sm=SocialMedia.objects.all()
        return render(request,'productsview.html',{'p':products,'c':contacts,'cat':category,'currentyr':currentyr,'sm':sm})
    elif 'others'== name:
        category='Other Products'
        products=Products.objects.filter(category='others')
        contacts=ContactDetails.objects.all()
        currentyr=datetime.now().year
        sm=SocialMedia.objects.all()
        return render(request,'productsview.html',{'p':products,'c':contacts,'cat':category,'currentyr':currentyr,'sm':sm})
    elif 'snacks'== name:
        category='Snacks'
        products=Products.objects.filter(category='snacks')
        contacts=ContactDetails.objects.all()
        currentyr=datetime.now().year
        sm=SocialMedia.objects.all()
        return render(request,'productsview.html',{'p':products,'c':contacts,'cat':category,'currentyr':currentyr,'sm':sm})
    
    else:
        return redirect('homePage')
    

def productsoffers(request):
    contacts=ContactDetails.objects.all()
    currentyr=datetime.now().year
    sm=SocialMedia.objects.all()
    offer=Offer.objects.all()
    p=Products.objects.all()
    return render(request,'productsoffers.html',{'c':contacts,'currentyr':currentyr,'sm':sm,'offer':offer,'p':p})


def privacypolicy(request):
    contacts=ContactDetails.objects.all()
    currentyr=datetime.now().year
    sm=SocialMedia.objects.all()
    offer=Offer.objects.all()
    p=Products.objects.all()
    return render(request,'privacypolicy.html',{'c':contacts,'currentyr':currentyr,'sm':sm,'offer':offer,'p':p})