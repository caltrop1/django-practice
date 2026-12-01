# accept user input using forms
# store that input in our Reservations table

from django import forms
from . import models

class newForm(forms.ModelForm):
    class Meta:
        model = models.Reservation
        fields = '__all__'