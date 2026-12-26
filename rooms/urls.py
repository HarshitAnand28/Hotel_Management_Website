from django.urls import path
from . import views

urlpatterns = [

    # Public website

    path('', views.home, name='home'),

    path('rooms/', views.room_list, name='room_list'),

    path( 'room/<int:pk>/', views.room_details, name='room_details'),

    # Admin panel
    path( 'admin-panel/login/', views.admin_login, name='admin_login'),

    path( 'admin-panel/logout/', views.admin_logout, name='admin_logout'),

    path( 'admin-panel/rooms/', views.room_dashboard, name='room_dashboard'),

    path( 'admin-panel/rooms/add/', views.add_room, name='add_room'),

    path( 'admin-panel/rooms/edit/<int:pk>/', views.edit_room, name='edit_room'),

    path( 'admin-panel/rooms/delete/<int:pk>/', views.delete_room, name='delete_room'),
]