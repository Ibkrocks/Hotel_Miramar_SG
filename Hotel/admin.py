from django.contrib import admin

from .models import  Standard_room, Family_room,Premium_room,Standard_suite,  Executive_suite,Presidential_suite, SliderImage, Booking
# Register your models here.



class StandardRoomAdmin(admin.ModelAdmin):
   
    list_display = [ 'room_id']
    

admin.site.register(Standard_room, StandardRoomAdmin)
admin.site.register(Family_room)
admin.site.register(Premium_room)
admin.site.register(Standard_suite)
admin.site.register(Executive_suite)
admin.site.register(Presidential_suite)






class SliderImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)
    ordering = ('order',)
    
admin.site.register(SliderImage, SliderImageAdmin)

class BookingAdmin(admin.ModelAdmin):
    list_display = ['total_days','formatted_booking_id', 'check_in_date', 'check_out_date', 'room']
    
    def formatted_booking_id(self, obj):
        return f'#{obj.booking_id}'
    formatted_booking_id.short_description = 'Booking ID'
    
    

admin.site.register(Booking, BookingAdmin)