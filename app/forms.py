from django.forms import ModelForm

from app.models import Telefon


class TelefonForm(ModelForm):
    class Meta:
        model = Telefon
        fields = ['name','tafsilot','narx','rasm1','rasm2','rasm3']