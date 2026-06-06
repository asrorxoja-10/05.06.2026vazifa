from django import forms

class KursArizaForm(forms.Form):
    YONALISHLAR = [
        ('backend', 'Backend'),
        ('frontend', 'Frontend'),
        ('dizayn', 'Dizayn'),
    ]

    toliq_ism = forms.CharField(
        max_length=100,
        label="To'liq ism-familiyangiz",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Jon Doe'})
    )
    telefon = models.CharField(
        max_length=20,
        label="Telefon raqamingiz",
        help_text="Format: +998901234567",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    yosh = forms.IntegerField(
        label="Yoshingiz",
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    yonalish = forms.ChoiceField(
        label="Yo'nalishni tanlang",
        choices=YONALISHLAR,
        initial='backend'  # Bonus topshiriq: boshlang'ich qiymat
    )
    tajriba_bor = forms.BooleanField(
        label="Avval dasturlash tajribangiz bormi?",
        required=False
    )
    qoshimcha = forms.CharField(
        label="Qo'shimcha izoh",
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3})
    )

    # 2.7 - Maxsus validatsiya: yosh kamida 14 bo'lishi kerak
    def clean_yosh(self):
        yosh_qiymati = self.cleaned_data.get('yosh')
        if yosh_qiymati and yosh_qiymati < 14:
            raise forms.ValidationError("Yosh kamida 14 bo'lishi kerak!")
        return yosh_qiymati

    # Bonus topshiriq: Telefon raqam +998 bilan boshlanishini tekshirish
    def clean_telefon(self):
        tel = self.cleaned_data.get('telefon')
        if tel and not tel.startswith('+998'):
            raise forms.ValidationError("Telefon raqami +998 bilan boshlanishi shart!")
        return tel

    # 2.8 - clean(): Bir nechta maydonni tekshirish
    # Agar yo'nalish 'backend' bo'lsa va tajriba bo'lmasa -> qo'shimcha maydon to'ldirilishi shart
    def clean(self):
        cleaned_data = super().clean()
        yonalish = cleaned_data.get('yonalish')
        tajriba_bor = cleaned_data.get('tajriba_bor')
        qoshimcha = cleaned_data.get('qoshimcha')

        if yonalish == 'backend' and not tajriba_bor:
            if not qoshimcha or qoshimcha.strip() == '':
                raise forms.ValidationError(
                    "Backend yo'nalishini tanladingiz va tajribangiz yo'q. "
                    "Iltimos, qo'shimcha maydonida nega aynan bu sohani tanlaganingizni izohlang!"
                )
        return cleaned_data