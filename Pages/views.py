from django.shortcuts import render

# Create your views here.



# VIEWS FOR OTHER PAGES
def about(request):
  return render(request, 'about.html')
def restaurant(request):
  return render(request, 'restaurant.html')
def blog(request):
  return render(request, 'blog.html')
def blog_single(request):
  return render(request, 'blog-single.html')