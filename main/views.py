from django.shortcuts import render, get_object_or_404

from .models import Product, Category
from .models import Contact

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message
        )

        return render(request, 'contact.html', {'success': True})

    return render(request, 'contact.html')


# ================= CATEGORY PRODUCT LIST =================

def product_list(request, category_slug):

    # GET CATEGORY
    category = get_object_or_404(
        Category,
        slug=category_slug
    )

    # FILTER PRODUCTS BY CATEGORY
    products = Product.objects.filter(
        category=category
    ).order_by('-created_at')

    return render(
        request,
        'products/list.html',
        {
            'category': category,
            'products': products
        }
    )


# ================= PRODUCT DETAIL (VIEW MORE) =================

def product_detail(request, slug):

    # GET SINGLE PRODUCT
    product = get_object_or_404(
        Product,
        slug=slug
    )

    return render(
        request,
        'product/detail.html',
        {
            'product': product
        }
    )


def home(request):
    return render(request, 'home/home.html')

def blog(request):
    return render(request, 'blog/blog.html')
def company_profile(request):
    return render(request, 'company_profile.html')

# def contact(request):
#     return render(request, 'contact.html')


def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message
        )

        return render(request, 'contact.html', {'success': True})

    return render(request, 'contact.html')
def Expeller(request):
    return render(request, 'home/Expeller.html')
def HP_oil(request):
    return render(request, 'home/HP_oil.html')
def infant_oil(request):
    return render(request, 'home/infant_oil.html')
def mustard_oil(request):
    return render(request, 'home/mustard_oil.html')
def bolt_oil(request):
    return render(request, 'home/bolt_oil.html')
def Ton_Oil_Expeller(request):
    return render(request, 'home/Ton_Oil_Expeller.html')
def card1(request):
    return render(request,'blog/card1.html')
def card2(request):
    return render(request,'blog/card2.html')
def card3(request):
    return render(request,'blog/card3.html')
def card4(request):
    return render(request,'blog/card4.html')
def card5(request):
    return render(request,'blog/card5.html')
def card6(request):
    return render(request,'blog/card6.html')
def choose(request):
    return render(request,'know_more/choose.html')
def construction(request):
    return render(request,'know_more/construction.html')
def ourclientele(request):
    return render(request,'know_more/ourclientele.html')
def research_development(request):
    return render(request,'know_more/research_development.html')
def vision(request):
    return render(request,'know_more/vision.html')