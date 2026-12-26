# from django.db import models

# # Create your models here.

# class room(models.Model):

#     room_id = models.CharField(max_length=100, unique=True, blank=True, null=True)
#     room_name = models.CharField(max_length=100)
#     room_type = models.CharField(max_length=50)
#     price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
#     guest_capacity = models.PositiveIntegerField()
#     amenities = models.TextField()
#     description = models.TextField()
#     image = models.ImageField(upload_to='rooms/')
#     is_available = models.BooleanField(default=True)


from django.db import models


class Room(models.Model):

    ROOM_TYPES = [
        ('Single', 'Single'),
        ('Double', 'Double'),
        ('Deluxe', 'Deluxe'),
        ('Suite', 'Suite'),
        ('Family', 'Family'),
    ]

    room_name = models.CharField(max_length=100)

    room_type = models.CharField(
        max_length=50,
        choices=ROOM_TYPES
    )

    price_per_night = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    guest_capacity = models.PositiveIntegerField()

    amenities = models.TextField()

    description = models.TextField()

    image = models.ImageField(upload_to='rooms/')

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.room_name