from django.urls import path
from . import views
from .views import category_products

urlpatterns = [
    # Main Pages
    path('', views.home, name='home'),  # Root URL (http://localhost:8000/)
    path('index/', views.home, name='index'),
    path('index/fashion/', views.fashion, name='fashion'),

    path('index/electronic/', views.electronic, name='electronic'),
    path('index/jewellery/', views.jewellery, name='jewellery'),

    # Navigation Menu Links
    path('best_sellers/', views.best_sellers, name='best_sellers'),
    path('gift_ideas/', views.gift_ideas, name='gift_ideas'),
    path('new_releases/', views.new_releases, name='new_releases'),
    path('todays_deals/', views.todays_deals, name='todays_deals'),
    path('customer_service/', views.customer_service, name='customer_service'),
    # Dropdown Links
    path('action/', views.action, name='action'),
    path('another-action/', views.another_action, name='another_action'),
    path('something-else/', views.something_else, name='something_else'),

    # Buttons
    path('buy_now/', views.buy_now, name='buy_now'),
    path('see_more/', views.see_more, name='see_more'),

    # Footer Section
    path('help_line/', views.help_line, name='help_line'),

    # ✅ Added Subscribe Path
     path('subscribe/', views.subscribe, name='subscribe'), 

    path('buy-now/', views.buy_now, name='buy_now'),
    path('see_more/', views.see_more, name='see_more'),
    
    path("login/", views.login_view, name="login"),
    path("", views.index, name="index"),
    path("reg2/", views.reg2, name="reg2"),  # Ensure the name matches

    path('category/<str:category_name>/', category_products, name='category_products'),

    
    
]

