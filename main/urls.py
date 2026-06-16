from django.urls import path

from . import views


urlpatterns = [

    # PRODUCT CATEGORY PAGE
    path(
        'products/<slug:category_slug>/',
        views.product_list,
        name='product_list'
    ),

    # PRODUCT DETAIL PAGE
    path(
        'product/<slug:slug>/',
        views.product_detail,
        name='product_detail'
    ),
    path('', views.home, name='home'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),
    path('company_profile/', views.company_profile, name='company_profile'),
    path('Expeller/', views.Expeller, name='Expeller'),
    path('bolt_oil', views.bolt_oil, name='bolt_oil'),
    path('HP_oil/', views.HP_oil, name='HP_oil'),
    path('infant_oil/', views.infant_oil, name='infant_oil'),
    path('mustard_oil/', views.mustard_oil, name='mustard_oil'),
    path('Ton_Oil_Expeller/', views.Ton_Oil_Expeller, name='Ton_Oil_Expeller'),
    path('card1/',views.card1,name='card1'),
    path('card2/',views.card2,name='card2'),
    path('card3/',views.card3,name='card3'),
    path('card4/',views.card4,name='card4'),
    path('card5/',views.card5,name='card5'),
    path('card6/',views.card6,name='card6'),
    path('choose/',views.choose,name='choose'),
    path('construction/',views.construction,name='construction'),
    path('research_development/',views.research_development,name='research_development'),
    path('vision/',views.choose,name='vision'),
    path('ourclientele/',views.ourclientele,name='ourclientele'),

]