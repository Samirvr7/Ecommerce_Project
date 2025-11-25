from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.shortcuts import render, get_object_or_404
from .models import Product, Category
# Main Pages
def home(request):
    return render(request, 'index.html')

def fashion(request):
    return render(request, 'fashion.html')

def electronic(request):
    return render(request, 'electronic.html')

def jewellery(request):
    return render(request, 'jewellery.html')

# Navigation Menu Links

def best_sellers(request):
    return render(request, 'best_sellers.html')

def gift_ideas(request):
    return render(request, 'gift_ideas.html')

def new_releases(request):
    return render(request, 'new_releases.html')

def todays_deals(request):
    return render(request, 'todays_deals.html')

def customer_service(request):
    return render(request, 'customer_service.html')

# Dropdown Links
def action(request):
    return render(request, 'action.html')

def another_action(request):
    return render(request, 'another_action.html')

def something_else(request):
    return render(request, 'something_else.html')

# Buttons
def buy_now(request):
    return render(request, 'buy_now.html')

def see_more(request):
    return render(request, 'see_more.html')

# Footer Section
def help_line(request):
    return render(request, 'help_line.html')

def subscribe(request):
    return render(request, 'subscribe.html') 

def buy_now(request):
    return render(request, 'store/buy_now.html')

def see_more(request):
    return render(request, 'store/see_more.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Authenticate user
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')  # Redirect to index page after login
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")

def index(request):
    return render(request, "index.html")

def reg2(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        # Check if user already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect("reg2")

        # Save user in database
        user = User.objects.create_user(username=username, email=email, password=password)
        user.first_name = fullname  # Store full name in first_name field
        user.save()

        messages.success(request, "Registration successful. Please log in.")
        return redirect("login")  # Redirect to login page

    return render(request, "registration.html")

def category_products(request, category_name):
    category = get_object_or_404(Category, name__iexact=category_name)  # Case-insensitive search
    products = Product.objects.filter(category=category)
    return render(request, 'category_products.html', {'category': category, 'products': products})
