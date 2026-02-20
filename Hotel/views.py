from django.shortcuts import get_object_or_404, render, redirect
from django.http import JsonResponse, HttpResponseRedirect
from datetime import datetime 
from .models import Room, Standard_room, Booking, Family_room, Premium_room, Standard_suite, Executive_suite, Presidential_suite
from django.contrib.auth.decorators import login_required
from Customers.models import Customer
from django.contrib import messages
from django.db.models import Q
# Create your views here.




def rooms(request):
  return render(request, 'rooms.html')

@login_required
def standard_rooms(request):

    if request.method == "POST":
          print(request.POST)
          room_id = request.POST.get('room_id')
          check_in_date = datetime.strptime(request.POST['checkin'], '%Y-%m-%d').date()
          check_out_date = datetime.strptime(request.POST['checkout'], '%Y-%m-%d').date()
          num_guests = int(request.POST['num_guests'])
          special_requests = request.POST.get('special_requests', '')

          # Retrieve the selected room and customer
          selected_room = get_object_or_404(Standard_room, room_id=room_id)
          
          customer = get_object_or_404(Customer, username=request.user.username)

          existing_bookings = Booking.objects.filter(
              room=selected_room,
              check_in_date__lte=check_out_date,
              check_out_date__gte=check_in_date
            )
          if existing_bookings.exists():
              messages.error(request, "The room is not available for the selected dates.")
              return redirect('booking-failed')  # Redirect back to the booking form
          # Check room availability
          if Booking.objects.filter(room=selected_room, check_in_date__lte=check_in_date, check_out_date__gte=check_out_date).exists():
        # Room is not available (overlapping booking exists)
              messages.error(request, "The room is not available for the selected dates.")
              return redirect('booking-failed')
            
          else:
              # Room is available, create booking
              booking = Booking.objects.create(
                  room=selected_room,
                  Customer=customer,
                  check_in_date=check_in_date,
                  check_out_date=check_out_date,
                  num_guests=num_guests,
                  special_requests=special_requests,
              )
              # Calculate total price (optional)
              booking.total_days = (check_out_date - check_in_date).days 
              booking.save()

              selected_room.is_booked = True
              selected_room.save()
              
              messages.success(request, "Room booked successfully!")
              return redirect('booking-success')  # Redirect to a success page
        
    else:
        room = Room.objects.all()[0]
        free_wifi = room.free_wifi
        electric_kettle = room.electric_kettle
        room_safe = room.room_safe
        hair_dryer = room.hair_dryer
        tv = room.tv_with_mirror_casting
        rain_shower = room.rain_shower
        work_desk = room.work_desk
        bath_robe_slippers = room.bath_robe_slippers 
          
          
        standard_room = Standard_room.objects.all()[0]
        bed = standard_room.bed_type
        # max_occupancy = standard_room.max_occupancy
        size_of_room = standard_room.size_of_room
        room_info = standard_room.room_information
        room_number = standard_room.room_number
        room_id = standard_room.room_id
        
        rooms_obj = Standard_room.objects.all()  # Fetch all room objects
        context = {
              "rooms": rooms_obj,
          
              'room_number':room_number,
              # 'max_occupancy': max_occupancy,
              'bed' : bed,
              'size_of_room' : size_of_room,
              'room_information' : room_info,

              'room_ids' : room_id,
              'free_wifi' : free_wifi,
              'electric_kettle' : electric_kettle,
              'room_safe' : room_safe,
              'hair_dryer' : hair_dryer,
              'tv' : tv,
              'rain_shower' : rain_shower,
              'hair_dryer' : hair_dryer,
              'work_desk' : work_desk,
              'bath_robe_slippers' : bath_robe_slippers,
                
          }
        return render(request, "Standard-Room.html", context)


  
@login_required
def family_rooms(request):
    if request.method == "POST":
        print(request.POST)
        room_id = request.POST.get('room_id')
        check_in_date = datetime.strptime(request.POST['checkin'], '%Y-%m-%d').date()
        check_out_date = datetime.strptime(request.POST['checkout'], '%Y-%m-%d').date()
        num_guests = int(request.POST['num_guests'])
        special_requests = request.POST.get('special_requests', '')

        # Retrieve the selected room and customer
        selected_room = get_object_or_404(Family_room, room_id=room_id)
        customer = get_object_or_404(Customer, username=request.user.username)

        # Check room availability
        existing_bookings = Booking.objects.filter(
            room=selected_room,
            check_in_date__lte=check_out_date,
            check_out_date__gte=check_in_date
        )

        if existing_bookings.exists():
            messages.error(request, "The room is not available for the selected dates.")
            return redirect('booking-failed')  # Redirect back to the booking form

        # Room is available, create booking
        booking = Booking.objects.create(
            room=selected_room,
            Customer=customer,
            check_in_date=check_in_date,
            check_out_date=check_out_date,
            num_guests=num_guests,
            special_requests=special_requests,
        )

        # Calculate total days
        booking.total_days = (check_out_date - check_in_date).days 
        booking.save()

        # Update the room's booking status
        selected_room.is_booked = True
        selected_room.save()

        messages.success(request, "Room booked successfully!")
        return redirect('booking-success')  # Redirect to a success page
    else:
        room = Room.objects.first()
        free_wifi = room.free_wifi
        electric_kettle = room.electric_kettle
        room_safe = room.room_safe
        hair_dryer = room.hair_dryer
        tv = room.tv_with_mirror_casting
        rain_shower = room.rain_shower
        work_desk = room.work_desk
        bath_robe_slippers = room.bath_robe_slippers 

        family_room = Family_room.objects.first()
        bed = family_room.bed_type
        size_of_room = family_room.size_of_room
        room_info = family_room.room_information
        room_number = family_room.room_number
        room_id = family_room.room_id

        rooms_obj = Family_room.objects.all()  # Fetch all room objects
        context = {
            "rooms": rooms_obj,
            'room_number': room_number,
            'bed': bed,
            'size_of_room': size_of_room,
            'room_information': room_info,
            'room_ids': room_id,
            'free_wifi': free_wifi,
            'electric_kettle': electric_kettle,
            'room_safe': room_safe,
            'hair_dryer': hair_dryer,
            'tv': tv,
            'rain_shower': rain_shower,
            'hair_dryer': hair_dryer,
            'work_desk': work_desk,
            'bath_robe_slippers': bath_robe_slippers,
        }
        return render(request, "Family-Room.html", context)


@login_required
def premium_rooms(request):
    if request.method == "POST":
        print(request.POST)
        room_id = request.POST.get('room_id')
        check_in_date = datetime.strptime(request.POST['checkin'], '%Y-%m-%d').date()
        check_out_date = datetime.strptime(request.POST['checkout'], '%Y-%m-%d').date()
        num_guests = int(request.POST['num_guests'])
        special_requests = request.POST.get('special_requests', '')

        # Retrieve the selected room and customer
        selected_room = get_object_or_404(Premium_room, room_id=room_id)
        customer = get_object_or_404(Customer, username=request.user.username)

        # Check room availability
        existing_bookings = Booking.objects.filter(
            room=selected_room,
            check_in_date__lte=check_out_date,
            check_out_date__gte=check_in_date
        )

        if existing_bookings.exists():
            messages.error(request, "The room is not available for the selected dates.")
            return redirect('booking-failed')  # Redirect back to the booking form

        # Room is available, create booking
        booking = Booking.objects.create(
            room=selected_room,
            Customer=customer,
            check_in_date=check_in_date,
            check_out_date=check_out_date,
            num_guests=num_guests,
            special_requests=special_requests,
        )

        # Calculate total days
        booking.total_days = (check_out_date - check_in_date).days 
        booking.save()

        # Update the room's booking status
        selected_room.is_booked = True
        selected_room.save()

        messages.success(request, "Room booked successfully!")
        return redirect('booking-success')  # Redirect to a success page
    else:
        room = Room.objects.first()
        free_wifi = room.free_wifi
        electric_kettle = room.electric_kettle
        room_safe = room.room_safe
        hair_dryer = room.hair_dryer
        tv = room.tv_with_mirror_casting
        rain_shower = room.rain_shower
        work_desk = room.work_desk
        bath_robe_slippers = room.bath_robe_slippers 

        premium_room = Premium_room.objects.first()
        bed = premium_room.bed_type
        size_of_room = premium_room.size_of_room
        room_info = premium_room.room_information
        room_number = premium_room.room_number
        room_id = premium_room.room_id

        rooms_obj = Premium_room.objects.all()  # Fetch all room objects
        context = {
            "rooms": rooms_obj,
            'room_number': room_number,
            'bed': bed,
            'size_of_room': size_of_room,
            'room_information': room_info,
            'room_ids': room_id,
            'free_wifi': free_wifi,
            'electric_kettle': electric_kettle,
            'room_safe': room_safe,
            'hair_dryer': hair_dryer,
            'tv': tv,
            'rain_shower': rain_shower,
            'hair_dryer': hair_dryer,
            'work_desk': work_desk,
            'bath_robe_slippers': bath_robe_slippers,
        }
        return render(request, "Premium-Room.html", context)



@login_required
def standard_suites(request):
    if request.method == "POST":
        print(request.POST)
        room_id = request.POST.get('room_id')
        check_in_date = datetime.strptime(request.POST['checkin'], '%Y-%m-%d').date()
        check_out_date = datetime.strptime(request.POST['checkout'], '%Y-%m-%d').date()
        num_guests = int(request.POST['num_guests'])
        special_requests = request.POST.get('special_requests', '')

        # Retrieve the selected room and customer
        selected_room = get_object_or_404(Standard_suite, room_id=room_id)
        customer = get_object_or_404(Customer, username=request.user.username)

        # Check room availability
        existing_bookings = Booking.objects.filter(
            room=selected_room,
            check_in_date__lte=check_out_date,
            check_out_date__gte=check_in_date
        )

        if existing_bookings.exists():
            messages.error(request, "The room is not available for the selected dates.")
            return redirect('booking-failed')  # Redirect back to the booking form

        # Room is available, create booking
        booking = Booking.objects.create(
            room=selected_room,
            Customer=customer,
            check_in_date=check_in_date,
            check_out_date=check_out_date,
            num_guests=num_guests,
            special_requests=special_requests,
        )

        # Calculate total days
        booking.total_days = (check_out_date - check_in_date).days
        booking.save()

        # Update the room's booking status
        selected_room.is_booked = True
        selected_room.save()

        messages.success(request, "Room booked successfully!")
        return redirect('booking-success')  # Redirect to a success page
    else:
        room = Room.objects.first()
        free_wifi = room.free_wifi
        electric_kettle = room.electric_kettle
        room_safe = room.room_safe
        hair_dryer = room.hair_dryer
        tv = room.tv_with_mirror_casting
        rain_shower = room.rain_shower
        work_desk = room.work_desk
        bath_robe_slippers = room.bath_robe_slippers 

        standard_suite_room = Standard_suite.objects.first()
        bed = standard_suite_room.bed_type
        size_of_room = standard_suite_room.size_of_room
        room_info = standard_suite_room.room_information
        room_number = standard_suite_room.room_number
        room_id = standard_suite_room.room_id

        rooms_obj = Standard_suite.objects.all()  # Fetch all room objects
        context = {
            "rooms": rooms_obj,
            'room_number': room_number,
            'bed': bed,
            'size_of_room': size_of_room,
            'room_information': room_info,
            'room_ids': room_id,
            'free_wifi': free_wifi,
            'electric_kettle': electric_kettle,
            'room_safe': room_safe,
            'hair_dryer': hair_dryer,
            'tv': tv,
            'rain_shower': rain_shower,
            'hair_dryer': hair_dryer,
            'work_desk': work_desk,
            'bath_robe_slippers': bath_robe_slippers,
        }
        return render(request, "Standard-Suite.html", context)

@login_required
def executive_suites(request):
    if request.method == "POST":
        print(request.POST)
        room_id = request.POST.get('room_id')
        check_in_date = datetime.strptime(request.POST['checkin'], '%Y-%m-%d').date()
        check_out_date = datetime.strptime(request.POST['checkout'], '%Y-%m-%d').date()
        num_guests = int(request.POST['num_guests'])
        special_requests = request.POST.get('special_requests', '')

        # Retrieve the selected room and customer
        selected_room = get_object_or_404(Executive_suite, room_id=room_id)
        customer = get_object_or_404(Customer, username=request.user.username)

        # Check room availability
        existing_bookings = Booking.objects.filter(
            room=selected_room,
            check_in_date__lte=check_out_date,
            check_out_date__gte=check_in_date
        )

        if existing_bookings.exists():
            messages.error(request, "The room is not available for the selected dates.")
            return redirect('booking-failed')  # Redirect back to the booking form

        # Room is available, create booking
        booking = Booking.objects.create(
            room=selected_room,
            Customer=customer,
            check_in_date=check_in_date,
            check_out_date=check_out_date,
            num_guests=num_guests,
            special_requests=special_requests,
        )

        # Calculate total days
        booking.total_days = (check_out_date - check_in_date).days
        booking.save()

        # Update the room's booking status
        selected_room.is_booked = True
        selected_room.save()

        messages.success(request, "Room booked successfully!")
        return redirect('booking-success')  # Redirect to a success page
    else:
        room = Room.objects.first()
        free_wifi = room.free_wifi
        electric_kettle = room.electric_kettle
        room_safe = room.room_safe
        hair_dryer = room.hair_dryer
        tv = room.tv_with_mirror_casting
        rain_shower = room.rain_shower
        work_desk = room.work_desk
        bath_robe_slippers = room.bath_robe_slippers 

        executive_suite_room = Executive_suite.objects.first()
        bed = executive_suite_room.bed_type
        size_of_room = executive_suite_room.size_of_room
        room_info = executive_suite_room.room_information
        room_number = executive_suite_room.room_number
        room_id = executive_suite_room.room_id

        rooms_obj = Executive_suite.objects.all()  # Fetch all room objects
        context = {
            "rooms": rooms_obj,
            'room_number': room_number,
            'bed': bed,
            'size_of_room': size_of_room,
            'room_information': room_info,
            'room_ids': room_id,
            'free_wifi': free_wifi,
            'electric_kettle': electric_kettle,
            'room_safe': room_safe,
            'hair_dryer': hair_dryer,
            'tv': tv,
            'rain_shower': rain_shower,
            'hair_dryer': hair_dryer,
            'work_desk': work_desk,
            'bath_robe_slippers': bath_robe_slippers,
        }
        return render(request, "Executive-Suite.html", context)


@login_required
def presidential_suites(request):
    if request.method == "POST":
        print(request.POST)
        room_id = request.POST.get('room_id')
        check_in_date = datetime.strptime(request.POST['checkin'], '%Y-%m-%d').date()
        check_out_date = datetime.strptime(request.POST['checkout'], '%Y-%m-%d').date()
        num_guests = int(request.POST['num_guests'])
        special_requests = request.POST.get('special_requests', '')

        # Retrieve the selected room and customer
        selected_room = get_object_or_404(Presidential_suite, room_id=room_id)
        customer = get_object_or_404(Customer, username=request.user.username)

        # Check room availability
        existing_bookings = Booking.objects.filter(
            room=selected_room,
            check_in_date__lte=check_out_date,
            check_out_date__gte=check_in_date
        )

        if existing_bookings.exists():
            messages.error(request, "The room is not available for the selected dates.")
            return redirect('booking-failed')  # Redirect back to the booking form

        # Room is available, create booking
        booking = Booking.objects.create(
            room=selected_room,
            Customer=customer,
            check_in_date=check_in_date,
            check_out_date=check_out_date,
            num_guests=num_guests,
            special_requests=special_requests,
        )

        # Calculate total days
        booking.total_days = (check_out_date - check_in_date).days 
        booking.save()

        # Update the room's booking status
        selected_room.is_booked = True
        selected_room.save()

        messages.success(request, "Room booked successfully!")
        return redirect('booking-success')  # Redirect to a success page
    else:
        room = Room.objects.first()
        free_wifi = room.free_wifi
        electric_kettle = room.electric_kettle
        room_safe = room.room_safe
        hair_dryer = room.hair_dryer
        tv = room.tv_with_mirror_casting
        rain_shower = room.rain_shower
        work_desk = room.work_desk
        bath_robe_slippers = room.bath_robe_slippers 

        presidential_suite_room = Presidential_suite.objects.first()
        bed = presidential_suite_room.bed_type
        size_of_room = presidential_suite_room.size_of_room
        room_info = presidential_suite_room.room_information
        room_number = presidential_suite_room.room_number
        room_id = presidential_suite_room.room_id

        rooms_obj = Presidential_suite.objects.all()  # Fetch all room objects
        context = {
            "rooms": rooms_obj,
            'room_number': room_number,
            'bed': bed,
            'size_of_room': size_of_room,
            'room_information': room_info,
            'room_ids': room_id,
            'free_wifi': free_wifi,
            'electric_kettle': electric_kettle,
            'room_safe': room_safe,
            'hair_dryer': hair_dryer,
            'tv': tv,
            'rain_shower': rain_shower,
            'hair_dryer': hair_dryer,
            'work_desk': work_desk,
            'bath_robe_slippers': bath_robe_slippers,
        }
        return render(request, "Presidential-Suite.html", context)


def booking_success(request):
  return render(request, 'booking-success.html')

def booking_failed(request):
  return render(request, 'booking-failed.html')


      
      
    
