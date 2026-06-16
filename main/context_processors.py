from .models import Product

def products_menu(request):
    return {
        'products': Product.objects.all()
    }

# def know_more_menu(request):
#     return {
#         'know_more': []
#     }