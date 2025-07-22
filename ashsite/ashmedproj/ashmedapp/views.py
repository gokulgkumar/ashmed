from django.shortcuts import render, redirect
from .models import Products, Carousel, Offer, NewsletterSubscriber
from datetime import datetime
from django.http import HttpResponse
from django.db.models import Q # Import Q for complex queries
from django.contrib import messages

def homePage(request):
    carousel_image = Carousel.objects.first()
    return render(request, 'index.html', {'car': carousel_image})

def productview(request, name):
    category_map = {
        'snacks': 'Snacks',
        'cakes': 'Cakes',
        'cookies': 'Cookies',
        'drinks': 'Drinks',
        'others': 'Other Products'
    }
    
    if name.lower() not in category_map:
        return redirect('homePage')

    category_title = category_map[name.lower()]
    products = Products.objects.filter(category__iexact=name)
    
    return render(request, 'productsview.html', {'p': products, 'cat': category_title})
    
def productsoffers(request):
    offer_details = Offer.objects.first()
    products_on_offer = Products.objects.filter(inoffer=True)
    
    return render(request, 'productsoffers.html', {'offer': offer_details, 'p': products_on_offer})

def privacypolicy(request):
    return render(request, 'privacypolicy.html')

def search_results(request):
    query = request.GET.get('q', '').strip()
    if query:
        results = Products.objects.filter(Q(name__icontains=query))
    else:
        results = Products.objects.none() 
    
    context = {
        'query': query,
        'results': results,
        'result_count': results.count()
    }
    return render(request, 'search_results.html', context)
    
def newsletter_signup(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        consent = request.POST.get('consent')

        if not consent:
            messages.error(request, "You must agree to the privacy policy to subscribe.")
            return redirect(request.META.get('HTTP_REFERER', 'homePage'))

        if email:
            subscriber, created = NewsletterSubscriber.objects.get_or_create(email=email)
            if created:
                status = 'subscribed'
            else:
                status = 'already_exists'
            return render(request, 'newsletter_thankyou.html', {'status': status})

    return redirect('homePage')