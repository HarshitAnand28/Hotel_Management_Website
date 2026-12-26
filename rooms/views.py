from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q
from django.core.paginator import Paginator

from .models import Room
from .forms import RoomForm

# Only staff users can access the admin panel
def staff_required(view_func):
    return user_passes_test(
        lambda user: user.is_authenticated and user.is_staff,
        login_url='admin_login'
    )(view_func)


# PUBLIC HOME PAGE
def home(request):

    featured_rooms = Room.objects.filter(is_available=True).order_by('-created_at')[:6]

    return render(request, 'home.html', {'featured_rooms': featured_rooms})


# PUBLIC ROOM LISTING WITH SEARCH AND FILTERS
def room_list(request):

    rooms = Room.objects.filter(is_available=True)

    search = request.GET.get('search', '').strip()
    room_type = request.GET.get('room_type', '')
    capacity = request.GET.get('capacity', '')

    if search:
        rooms = rooms.filter(
            Q(room_name__icontains=search) |
            Q(description__icontains=search) |
            Q(amenities__icontains=search)
        )

    if room_type:
        rooms = rooms.filter(room_type=room_type)

    if capacity:
        try:
            capacity_value = int(capacity)

            if capacity_value > 0:
                rooms = rooms.filter(guest_capacity__gte=capacity_value)
            else:
                messages.error( request, 'Guest capacity must be greater than zero.')

        except ValueError:
            messages.error(request, 'Invalid guest capacity.')

    paginator = Paginator(rooms.order_by('price_per_night'), 9)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'room_list.html', {
        'page_obj': page_obj,
        'rooms': page_obj.object_list,
        'search': search,
        'selected_type': room_type,
        'capacity': capacity,
        'room_types': Room.ROOM_TYPES,
    })

# INDIVIDUAL ROOM DETAILS
def room_details(request, pk):

    room = get_object_or_404( Room, pk=pk, is_available=True)

    return render(request, 'room_details.html', {'room': room})


# ADMIN LOGIN
def admin_login(request):

    if request.user.is_authenticated and request.user.is_staff:
        return redirect('room_dashboard')

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:

            login(request, user)
            return redirect('room_dashboard')

        messages.error(
            request,
            'Invalid username or password, or you do not have admin access.'
        )

    return render(request, 'admin_panel/login.html')


# ADMIN LOGOUT
@staff_required
def admin_logout(request):

    if request.method == 'POST':
        logout(request)
        messages.success(request, 'Logged out successfully.')

    return redirect('admin_login')


# VIEW ALL ROOMS
@staff_required
def room_dashboard(request):

    rooms = Room.objects.all().order_by('-id')

    return render(request, 'admin_panel/dashboard.html', {
        'rooms': rooms
    })


# ADD ROOM
@staff_required
def add_room(request):

    if request.method == 'POST':

        form = RoomForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Room added successfully!'
            )

            return redirect('room_dashboard')

    else:
        form = RoomForm()

    return render(request, 'admin_panel/room_form.html', {
        'form': form,
        'title': 'Add New Room'
    })


# EDIT ROOM
@staff_required
def edit_room(request, pk):

    room = get_object_or_404(Room, pk=pk)

    if request.method == 'POST':

        form = RoomForm(
            request.POST,
            request.FILES,
            instance=room
        )

        if form.is_valid():

            form.save()

            messages.success(request,'Room updated successfully!')

            return redirect('room_dashboard')

    else:
        form = RoomForm(instance=room)

    return render(request, 'admin_panel/room_form.html', {
        'form': form,
        'title': 'Edit Room'
    })


# DELETE ROOM
@staff_required
def delete_room(request, pk):

    room = get_object_or_404(Room, pk=pk)

    if request.method == 'POST':

        room.delete()

        messages.success(request,'Room deleted successfully!')

    return redirect('room_dashboard')