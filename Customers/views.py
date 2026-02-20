from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from .models import Customer, ContactForm
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import auth
from .forms import UpdateProfileForm


# Create your views here.


def home(request):
    
    if request.user.is_authenticated:
        username = request.user.username
    else:
        username = None
    
    return render(request, 'home.html', {'username': username})




# view for registration of new users
def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('firstname')
        last_name = request.POST.get('lastname')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        
        
        
        
        if not username :
              messages.error(request, 'Please complete the form')
              return redirect('register')
            
        if len(username) <3:
          messages.error(request, 'Username must be at least 3 characters')
          return redirect('register')  
        
        if password1 == password2:
            if Customer.objects.filter(username=username).exists():
                messages.info(request,'Username Taken')
                return redirect('register')
            elif Customer.objects.filter(email=email).exists():
                messages.info(request,'Email Taken')
                return redirect('register')
            
            else:
            
                customer = Customer.objects.create_user(username=username, email=email, password=password1)
                customer.first_name = first_name
                customer.last_name = last_name
                print('user created successfully')
                customer.save()
            
        
        else:
            print('passwords dont match')
            return redirect('register')
            
        return redirect('/')
    
        
    else:
       return render(request, 'register.html')


def login(request):
  if request.method == 'POST':
    username = request.POST.get('username')
    password = request.POST.get('password')
    password2 = request.POST.get('password2')

    # Check if all fields are provided
    if username and password and password2: 
      # Check password confirmation
      if password != password2:
        messages.error(request, 'Passwords do not match')
        return redirect('login')  # Redirect to login on mismatch

      user = auth.authenticate(request, username=username, password=password)
      if user is not None:
        auth.login(request, user)
        return redirect('/')
      else:
        messages.info(request, 'Invalid credentials provided')
    else:
      messages.error(request, 'Username, password or confirmation password missing')
    return redirect('login')

  else:
    return render(request, 'login.html')

def logout(request):
    auth.logout(request)
    return redirect('/')


from django.shortcuts import render, redirect


def contact_us(request):
  if request.method == 'POST':
    # Extract data from form
    name = request.POST.get('name')
    email = request.POST.get('email')
    subject = request.POST.get('subject')
    message = request.POST.get('message')

    # Create ContactForm object
    contact_form = ContactForm(name=name, email=email, subject=subject, message=message)

    # Validate (optional) and save form data
    if not name or not email or not message:
        messages.error(request, 'Please fill in the form')
      
    else:
      # Save data to model
      contact_form = ContactForm(name=name, email=email, subject=subject, message=message)
      contact_form.save()
      # Success message (optional)
      success_message = "Thank you for contacting us! We will get back to you soon."
      return render(request, 'contact.html', {'message': success_message})  # Pass success message to template

  # If form is not submitted (GET request)
  form = None  # No form object needed

  return render(request, 'contact.html', {'form': form})




@login_required
def profile(request):
    if request.method == 'POST':
        form = UpdateProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            # Check for existing username (excluding the current user)
            existing_username = form.cleaned_data['username']
            if Customer.objects.filter(username=existing_username).exclude(pk=request.user.pk).exists():
                messages.error(request, 'Username already exists!')
                return render(request, 'profile.html', context={'form': form})

            # Check for existing email (excluding the current user)
            existing_email = form.cleaned_data['email']
            if Customer.objects.filter(email=existing_email).exclude(pk=request.user.pk).exists():
                messages.error(request, 'Email already exists!')
                return render(request, 'profile.html', context={'form': form})

            # Save form data if no conflicts
            form.save()
            messages.success(request, 'Your profile was successfully updated!')
            return redirect('profile')  # Redirect to the profile page
    else:
        form = UpdateProfileForm(instance=request.user)

    context = {'form': form}
    return render(request, 'profile.html', context)
  

