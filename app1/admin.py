from django.contrib import admin
from .models import Category, Menu, Branch, Xodim, Savat
from django.utils.html import format_html


admin.site.register(Branch)
admin.site.register(Xodim)



@admin.register(Savat)
class SavatAdmin(admin.ModelAdmin):
    list_display = ('id', 'ovqat', 'quantity', 'total_price')
    list_display_links = ('id', 'ovqat')




@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'slug', 'is_menu', 'is_active')
    list_display_links = ('id','name')

    
    
    @admin.display(description='Menu holati', ordering='is_menu', empty_value='???')
    def show_menu(self, obj):
        return f'✅ Menuda korinadi' if obj.is_menu else '❌ Menuda korinmaydi'



    @admin.display(description='Sotuvda mavjudligi', ordering='is_active', empty_value='???')
    def show_active(self, obj):
        return f'✅ Ovqat bor' if obj.is_active else '❌ Ovqat qolmadi'

    
    @admin.display(description='Ovqatlar soni')
    def ovqat_soni(self, obj):
        return obj.ovqatlar.all().count()
        


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'info', 'show_price', 'image', 'show_is_active', 'category')
    list_display_links = ('id','name')


    @admin.display(description='Tavsif')
    def show_info(self, obj):
        html = """
            <span title='{}'>{}...</span> 
        """
        return format_html(html, obj.info, obj.info[:25])
        
    @admin.display(description='Narx', ordering='price', empty_value='???')
    def show_price(self, obj):
        if obj.discount:
            html = """
                <del style='color: red;'>{}</del><br>
                <span style='color: green;'>{}</span>
            """
            return format_html(html, f"{obj.price:,}", obj.get_price())
        return obj.get_price()


    @admin.display(description='Sotuvda mavjudligi', ordering='is_active', empty_value='???')
    def show_is_active(self, obj):
        return f'✅ Ovqat bor' if obj.is_active else '❌ Ovqat qolmadi'



    @admin.display(description='Rasm', empty_value='???')
    def show_image(self, obj):
        if obj.image:
            html = "<img src='{}' width='150px' height='150px'>"
            return format_html(html, obj.image.url)                     




from django.contrib import admin
from .models import Reservation

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone', 'branch', 'date', 'time', 'guests', 'zone', 'status')
    list_filter = ('status', 'branch', 'date', 'zone')
    search_fields = ('full_name', 'phone')
    list_editable = ('status',)

        









