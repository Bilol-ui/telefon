from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from .models import Telefon
from .forms import TelefonForm
# Create your views here.
def telefonlar_royxati(request):
    telefonlar = Telefon.objects.all()
    return render(request,'app/royxat.html',{'telefonlar':telefonlar})

def telefon_qoshish(request):
    if request.method == 'POST':
        forma = TelefonForm(request.POST,request.FILES)
        if forma.is_valid():
            forma.save()
            return redirect('telefonlar_royxati')
    else:
        forma = TelefonForm()
    return render(request,'app/qoshish.html',{'forma':forma})
def telefon_ochirish(request,pk):
    telefon = get_object_or_404(Telefon,pk=pk)
    telefon.delete()
    return redirect('telefonlar_royxati')