from django import forms
from .models import Room


class RoomForm(forms.ModelForm):

    class Meta:
        model = Room
        fields = '__all__'

        widgets = {
            'room_name': forms.TextInput(attrs={'class': 'form-control'}),
            'room_type': forms.Select(attrs={'class': 'form-select'}),
            'price_per_night': forms.NumberInput(attrs={'class': 'form-control'}),
            'guest_capacity': forms.NumberInput(attrs={'class': 'form-control'}),
            'amenities': forms.Textarea(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'is_available': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean_price_per_night(self):
        price = self.cleaned_data['price_per_night']

        if price <= 0:
            raise forms.ValidationError("Price must be greater than zero.")

        return price

    def clean_guest_capacity(self):
        capacity = self.cleaned_data['guest_capacity']

        if capacity < 1:
            raise forms.ValidationError("Guest capacity must be at least 1.")

        return capacity