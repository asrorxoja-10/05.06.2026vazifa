from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import KursArizaForm
from .models import KursAriza


def ariza_view(request):
    if request.method == 'POST':
        form = KursArizaForm(request.POST)
        if form.is_valid():
            # 2.6 - cleaned_data dan foydalanish va ma'lumotni bazaga saqlash
            data = form.cleaned_data

            KursAriza.objects.create(
                toliq_ism=data['toliq_ism'],
                telefon=data['telefon'],
                yosh=data['yosh'],
                yonalish=data['yonalish'],
                tajriba_bor=data['tajriba_bor'],
                qoshimcha=data['qoshimcha']
            )

            # Bonus topshiriq: Muvaffaqiyat xabari
            messages.success(request, "Arizangiz muvaffaqiyatli qabul qilindi!")

            # Redirect (PRG - Post/Redirect/Get pattern)
            return redirect('ariza')
    else:
        form = KursArizaForm()

    return render(request, 'ariza.html', {'form': form})