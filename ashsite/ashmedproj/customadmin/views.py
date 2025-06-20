from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from .forms import ProductForm
from ashmedapp.models import Products,ContactDetails,Carousel, Offer, SocialMedia
from django.contrib.admin.views.decorators import staff_member_required
# Create your views here.
@staff_member_required
def admin_login(request):
    
    return render(request,'admin_login.html')

@staff_member_required
def admin_dashboard(request):
    try:

        if request.user.is_authenticated and request.user.is_superuser:
            return render(request,'admin_dashboard.html')
        
        
        if request.method=='POST':
            username=request.POST['username']
            password=request.POST['password']
            user_obj=authenticate(username=username,password=password)
            print(user_obj,'user_obj')
            if user_obj and user_obj.is_superuser:
                login(request,user_obj)
                return render(request,'admin_dashboard.html')
            
            messages.info(request,'Please check your login details')
            return redirect('admin_login')
        
    except Exception as e:
        print (e)

@staff_member_required
def admin_products(request):
    c=Products.objects.all().count()

    return render(request,'admin_products.html',{'c':c})


def logout_admin(request):
    logout(request)
    return redirect('admin_login')

@staff_member_required
def add_product(request):
    form=ProductForm()
    return render(request,'admin_products_add.html',{'form':form})

@staff_member_required
def product_add(request):
    if request.method=='POST':
        name=request.POST['name']
        stock=request.POST['stock']
        price=request.POST['price']
        category=request.POST['category']
        image=request.FILES.get('image')
        saveproduct=Products(name=name,stock=stock,price=price,category=category,productimage=image)
        saveproduct.save()

        messages.info(request,'Product successfully added')
        return redirect('add_product')

@staff_member_required
def admin_products_view(request):
    products=Products.objects.all()
    cakescount=Products.objects.filter(category='cakes').count()
    cookiescount=Products.objects.filter(category='cookies').count()
    drinkscount=Products.objects.filter(category='drinks').count()
    snackscount=Products.objects.filter(category='snacks').count()
    otherscount=Products.objects.filter(category='others').count()
    print(products,'pro')
    return render(request,'admin_products_view.html',{'products':products,'cakescount':cakescount,'cookiescount':cookiescount,'drinkscount':drinkscount,'snackscount':snackscount,'otherscount':otherscount})

@staff_member_required
def delete_product(request,id):
    product=Products.objects.get(id=id)
    product.delete()
    return redirect('admin_products_view')

@staff_member_required
def admin_contacts(request):
    return render(request,'admin_contacts.html')

@staff_member_required
def admin_contacts_edit(request):

    if request.method =='POST':
        contacts=ContactDetails.objects.all()
        contacts.delete()
        address1=request.POST['address1']
        address2=request.POST['address2']
        eircode=request.POST['eircode']
        country=request.POST['country']
        phone=request.POST['phone']
        newcontacts= ContactDetails(address1=address1,address2=address2,eircode=eircode,country=country,phone=phone)
        newcontacts.save()
        messages.success(request,'Contacts updated successfully')
        return redirect('admin_contacts')

@staff_member_required
def viewproductadminitem(request,name):
    if name in ['cakes', 'Cakes']:
        category='Cakes'
        products=Products.objects.filter(category='cakes')
        return render(request,'admin_products_item.html',{'p':products,'cat':category})
    elif name in ['cookies', 'Cookies']:
        category = 'Cookies'
        products = Products.objects.filter(category='cookies')
        return render(request, 'admin_products_item.html', {'p': products, 'cat': category})
    
    elif name in ['drinks', 'Drinks']:
        category = 'Drinks'
        products = Products.objects.filter(category='drinks')
        return render(request, 'admin_products_item.html', {'p': products, 'cat': category})
    
    elif name in ['others', 'Other Products']:
        category = 'Other Products'
        products = Products.objects.filter(category='others')
        return render(request, 'admin_products_item.html', {'p': products, 'cat': category})
    
    elif name in ['snacks', 'Snacks']:
        category = 'Snacks'
        products = Products.objects.filter(category='snacks')
        return render(request, 'admin_products_item.html', {'p': products, 'cat': category})

@staff_member_required
def edit_product(request,id):
    p=Products.objects.get(id=id)
    cat= p.category.capitalize()
    print('cat',cat)
    return render(request,'admin_products_edit.html',{'p':p,'cat':cat})

@staff_member_required
def edit_product_item(request,id):
    p=Products.objects.get(id=id)
    if request.method=='POST':
        p.name=request.POST['name']
        p.stock=request.POST['stock']
        p.price=request.POST['price']
        p.category=request.POST['category']
        product_oldImage=p.productimage
        product_newImage=request.FILES.get('image')
        print('product_newImage',product_newImage)
        if product_oldImage != None and product_newImage == None:
            p.productimage=product_oldImage
            print(p.productimage,'a')
        else:
            p.productimage=product_newImage
            print('b',p.productimage)
        p.save()
        messages.success(request,'Product updated successfully')
        return redirect('edit_product', id=p.id)

@staff_member_required
def admin_carousel(request):
    return render(request,'admin_carousel.html')

@staff_member_required
def carousel(request):
    if request.method=='POST':
        ExistingImage=Carousel.image
        newImage=request.FILES.get('image')
        saveimages=Carousel(image=newImage)
        saveimages.save()
        return redirect('admin_carousel')

@staff_member_required
def offer_product(request,id):
    p=Products.objects.get(id=id)
    cat= p.category.capitalize()
    print('cat',cat)
    return render(request,'admin_products_offers.html',{'p':p,'cat':cat})

@staff_member_required
def product_offer(request,id):
    p=Products.objects.get(id=id)
    cat=p.category
    if request.method=='POST':
        p.newofferprice=request.POST['price']
        p.inoffer=1
        p.save()
        return redirect('viewproductadminitem',name=cat)
    
@staff_member_required
def removeoffer_product(request,id):
    p=Products.objects.get(id=id)
    cat=p.category
    p.newofferprice=0
    p.inoffer=0
    p.save()
    return redirect('viewproductadminitem',name=cat)
    

def admin_products_addoffer(request):
    return render(request,'admin_products_addoffer.html')

def add_offer(request):
    if request.method=='POST':
        title=request.POST[ 'title']
        offersave=Offer(title=title)
        offersave.save()
        messages.info(request,'Offer added successfully')
        return redirect('admin_products_addoffer')
    
def admin_social_media(request):
    sm=SocialMedia.objects.all()
    return render(request,'admin_social_media.html',{'sm':sm})

def admin_add_social_media(request):
    if request.method=='POST':
        insta=request.POST['instagram']
        fb=request.POST['facebook']
        sm=SocialMedia(instagram=insta,facebook=fb)
        sm.save()
        messages.info(request,'Accounts added successfully')
        return redirect('admin_social_media')
    
def activate_accnt(request):
    sm_objects=SocialMedia.objects.all()
    for sm in sm_objects:
        sm.activation = 1
        sm.save()
        messages.info(request,'Accounts activated successfully')
        return redirect('admin_social_media')

def deactivate_accnt(request):
    sm_objects=SocialMedia.objects.all()
    for sm in sm_objects:
        sm.activation = 0
        sm.save()
        messages.info(request,'Accounts deactivated successfully')
        return redirect('admin_social_media')
    