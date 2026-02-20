from django.contrib import admin
from .models import Customer  , ContactForm


# Register your models here.
class CustomerAdmin(admin.ModelAdmin):
   
    list_display = [ 'username','first_name', 'last_name', 'email']
admin.site.register(Customer, CustomerAdmin)


class ContactFormAdmin(admin.ModelAdmin):
    list_display = [ 'name', 'email', 'subject']

admin.site.register(ContactForm, ContactFormAdmin)

