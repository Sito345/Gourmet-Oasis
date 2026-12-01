from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(max_length=50, blank=True)
    is_menu = models.BooleanField(verbose_name='Menuda korinishi', choices=[
    (True, 'Korinadi'),
    (False, 'Korinmaydi')
    ])
    is_active = models.BooleanField(default=True, verbose_name='Tugab qolmadimi') 
    

    def __str__(self):
        return f'{self.name}'



    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
            return super(Category, self).save(*args, **kwargs)


    class Meta:
        verbose_name = 'categoriya'
        verbose_name_plural = 'categoriyalar'


class Menu(models.Model):
    name = models.CharField(max_length=50)
    info = models.TextField()
    price = models.PositiveIntegerField()
    discount = models.PositiveSmallIntegerField(default=0, verbose_name='skidka(0-100%)')
    image = models.ImageField(upload_to='menu/')
    is_active = models.BooleanField(default=True, verbose_name='Ovqat qoldimi?')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='ovqatlar')


    def get_int_price(self):
        narx = self.price * (1 - self.discount / 100)
        return int(narx)


    def get_price(self):
        return f"{self.get_int_price():,}"



    class Meta:
        verbose_name = 'ovqat'
        verbose_name_plural = 'ovqatlar'




    def __str__(self):
        return f'{self.name}'




class Branch(models.Model):
    icon = models.CharField(max_length=56, verbose_name='iconkasini nomi', default='fa-solid fa-hotel')
    name = models.CharField(max_length=128)
    address = models.CharField(max_length=128)
    phone = models.CharField(max_length=20)
    start_time = models.TimeField(default= '09:00:00')
    end_time = models.TimeField(default= '21:00:00')
    is_24_7 = models.BooleanField(default=False, verbose_name='24 soat ishlimizmi?')


    class Meta:
        verbose_name = 'filial'
        verbose_name_plural = 'filiallar'


    def get_ish_vaqti(self):
        if not self.is_24_7:
            start_vaqti = self.start_time.strftime('%H:%M')
            end_vaqti = self.end_time.strftime('%H:%M')
            return f'Ochiq{start_vaqti}-{end_vaqti}'
        else:
            return 'Tun-u kun (24-7)'




    def __str__(self):
        return f'{self.name}'

class Xodim(models.Model):

    lavozimlar = [
        ('cheff', 'Bosh oshpaz'),
        ('con', 'shirinlik ustasi'),
        ('men', 'bosh meneger'),
        ('bar', 'barista'),
        ('off', 'ofitsiant'),
        ('boss', 'boshliq'),
        ('far', 'farrosh')

    ]


    name = models.CharField(max_length=50)
    position = models.CharField(max_length=5, choices=lavozimlar)
    info = models.TextField()
    avatar = models.ImageField(upload_to='xodim/')
    maosh = models.PositiveIntegerField(default=4_000_000)
    filial = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True, related_name='xodimlar')



    def get_position(self):
        return dict(self.lavozimlar)[self.position]



    class Meta:
        verbose_name = 'xodim'
        verbose_name_plural = 'xodimlar'


    def __str__(self):
        return f'{self.name}'






class Savat(models.Model):
    ovqat = models.ForeignKey(Menu, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.PositiveIntegerField(default=0, null= True, blank=True, editable=False)



    def get_total_price(self):
        return f"{self.total_price:,}"



    def save(self, *args, **kwargs):
        self.total_price = self.ovqat.get_int_price() * self.quantity
        return super(Savat, self).save(*args, **kwargs)


    def __str__(self):
        return f"Ovqat: {self.ovqat.name} | Total price: {self.total_price} | Quantity: {self.quantity}"




    class Meta:
        verbose_name = 'Savatcha'
        verbose_name_plural = 'Savatchadagilar'




class Reservation(models.Model):
    ZONA_CHOICES = [
        ('main', 'Asosiy Zal'),
        ('terrace', 'Yozgi Terrasa'),
        ('vip', 'VIP Kabina'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('confirmed', 'Tasdiqlangan'),
        ('cancelled', 'Bekor qilingan'),
    ]

    full_name = models.CharField(max_length=150, verbose_name="Mijoz ismi")
    phone = models.CharField(max_length=30, verbose_name="Telefon raqami")
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='reservations', verbose_name="Filial")
    guests = models.PositiveIntegerField(default=2, verbose_name="Mehmonlar soni")
    date = models.DateField(verbose_name="Sana")
    time = models.TimeField(verbose_name="Vaqt")
    zone = models.CharField(max_length=20, choices=ZONA_CHOICES, default='main', verbose_name="Zal/Zona")
    notes = models.TextField(blank=True, null=True, verbose_name="Qo'shimcha izoh")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holati")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")

    class Meta:
        verbose_name = 'Stol bandlovi'
        verbose_name_plural = 'Stol bandlovlari'
        ordering = ['-created_at']

    def get_zone_display_uz(self):
        return dict(self.ZONA_CHOICES).get(self.zone, self.zone)

    def __str__(self):
        return f"{self.full_name} - {self.branch.name} ({self.date} {self.time})"









