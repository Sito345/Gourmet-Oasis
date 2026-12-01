from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Category, Menu, Branch, Xodim, Savat, Reservation
from .utils import send_check_tg
# from .forms import BranchForm


def navbar(index=0):
    active_class_name = 'text-amber-600 border-b-2 border-amber-600 px-1 py-2 text-sm'
    not_active = 'text-gray-600 hover:text-amber-600 transition px-1 py-2 text-sm'
    linklar = [
        {
            'name': 'Bosh sahifa',
            'class': not_active,
            'url_name': 'home'
        },
        {
            'name': 'Biz haqimizda',
            'class': not_active,
            'url_name': 'about_us'
        },
        {
            'name': 'Menyu',
            'class': not_active,
            'url_name': 'menu'
        },
        {
            'name': 'Xodimlarimiz',
            'class': not_active,
            'url_name': 'staff'
        },
        {
            'name': 'Filiallar',
            'class': not_active,
            'url_name': 'branch'
        },
        {
            'name': 'Aloqa',
            'class': not_active,
            'url_name': 'contact'
        },
    ]

    if index is not None and 0 <= index < len(linklar):
        linklar[index]['class'] = active_class_name

    return linklar


def _get_cart_json():
    savat_qs = Savat.objects.select_related('ovqat').all().order_by('-id')
    items = []
    abs_total = 0

    for s in savat_qs:
        abs_total += s.total_price
        items.append({
            'id': s.id,
            'ovqat_id': s.ovqat.id,
            'name': s.ovqat.name,
            'image': s.ovqat.image.url if s.ovqat.image else '',
            'quantity': s.quantity,
            'unit_price': s.ovqat.get_int_price(),
            'total_price': s.total_price,
        })

    return {
        'status': 'ok',
        'savat_count': savat_qs.count(),
        'abs_total': abs_total,
        'items': items,
    }


def index(request):
    categories = Category.objects.filter(is_menu=True)
    ovqatlar = Menu.objects.all().order_by('-id')[:6]
    xodimlar = Xodim.objects.all()[:4]
    filiallar = Branch.objects.all()[:3]

    ctx = {
        'categories': categories,
        'meals': ovqatlar,
        'staff': xodimlar,
        'branches': filiallar,
        'linklar': navbar(index=0),
        'savat_count': Savat.objects.all().count()
    }
    return render(request, 'index.html', ctx)


def menu(request):
    categories = Category.objects.all()
    savat_qs = Savat.objects.select_related('ovqat').all().order_by('-id')
    savat_items = {item.ovqat.id: item.quantity for item in savat_qs}
    abs_total = sum([x.total_price for x in savat_qs])

    ctx = {
        'linklar': navbar(index=2),
        'categories': categories,
        'savat_count': savat_qs.count(),
        'savat_items': savat_items,
        'savat_list': savat_qs,
        'abs_total': f"{abs_total:,}",
    }
    return render(request, 'menu.html', ctx)


def about(request):
    ctx = {
        'linklar': navbar(index=1),
        'savat_count': Savat.objects.all().count()
    }
    return render(request, 'about_us.html', ctx)

def contact(request):
    ctx = {
        'linklar': navbar(index=5),
        'savat_count': Savat.objects.all().count(),
    }

    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        subject = request.POST.get('subject', '')
        message_text = request.POST.get('message')

        tg_message = f"""
<b>📩 Yangi murojaat (Aloqa sahifasi)!</b>

***************
<b>Ism:</b> {name}
<b>Telefon:</b> {phone}
<b>Mavzu:</b> {subject if subject else "Ko'rsatilmagan"}
<b>Xabar:</b> {message_text}
***************
"""
        try:
            send_check_tg(tg_message)
        except Exception:
            pass

        ctx['success'] = "Xabaringiz muvaffaqiyatli yuborildi! Tez orada operatorimiz siz bilan bog'lanadi."

    return render(request, 'contact.html', ctx)


def staff(request):
    xodimlar = Xodim.objects.all()[:4]
    ctx = {
        'linklar': navbar(index=3),
        'staff': xodimlar,
        'savat_count': Savat.objects.all().count()
    }
    return render(request, 'staff.html', ctx)


def branch(request):
    ctx = {
        'linklar': navbar(index=4),
        'savat_count': Savat.objects.all().count()
    }
    return render(request, 'branch.html', ctx)


def savat(request, key=0):
    maxsulotlar = Savat.objects.all().order_by('-id')
    abs_total = sum([x.total_price for x in maxsulotlar])

    ctx = {
        'linklar': navbar(index=None),
        'maxsulotlar': maxsulotlar,
        'savat_count': maxsulotlar.count(),
        'absolute_total_price': f"{abs_total:,}",
        'with_dastavka': f"{(abs_total + 10000):,}"
    }

    if key:
        ctx['success'] = 'Buyurtmangiz qabul qilindi. Tez orada siz bilan bog\'lanamiz. Rahmat!'

    return render(request, 'savatcha.html', ctx)


def add_savat(request, ovqat_id):
    ovqat = Menu.objects.filter(id=ovqat_id).first()
    if not ovqat:
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'status': 'error'}, status=404)
        return redirect('menu')

    savat_obj, created = Savat.objects.get_or_create(ovqat=ovqat)
    if not created:
        savat_obj.quantity += 1
        savat_obj.save()

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        data = _get_cart_json()
        data['ovqat_id'] = ovqat.id
        data['quantity'] = savat_obj.quantity
        return JsonResponse(data)

    url = request.GET.get('url', 'cart')
    return redirect(url)


def remove_savat(request, savat_id, one_delete=0):
    if request.GET.get('by') == 'ovqat':
        savat_obj = Savat.objects.filter(ovqat_id=savat_id).first()
    else:
        savat_obj = Savat.objects.filter(id=savat_id).first()

    ovqat_id = savat_obj.ovqat.id if savat_obj else savat_id
    qty = 0

    if savat_obj:
        if one_delete:
            savat_obj.delete()
            qty = 0
        else:
            savat_obj.quantity -= 1
            if savat_obj.quantity <= 0:
                savat_obj.delete()
                qty = 0
            else:
                savat_obj.save()
                qty = savat_obj.quantity

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        data = _get_cart_json()
        data['ovqat_id'] = ovqat_id
        data['quantity'] = qty
        return JsonResponse(data)

    return redirect('cart')


def clear_savat(request):
    try:
        Savat.objects.all().delete()
    except Exception:
        pass

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse(_get_cart_json())

    return redirect('cart')


def order(request):
    if request.POST:
        ism = request.POST.get('ism')
        phone = request.POST.get('phone')
        adress = request.POST.get('address')
        savat_qs = Savat.objects.all()

        shablon = ""
        for i in savat_qs:
            shablon += f"""
Mahsulot nomi: {i.ovqat.name}
Mahsulot soni: {i.quantity}
Mahsulot tan narxi: {i.ovqat.get_price()}
Mahsulot umumiy narxi: {i.get_total_price()}

***************
"""

        message = f"""
<b> Yangi buyurtma</b>

***************
{shablon}

Buyurtmachi: {ism}
Phone: {phone}
Address: {adress}

Admin bilan bog'lanish uchun: <a href="https://t.me/SITO345">Telegram</a>
"""
        send_check_tg(message)

        try:
            savat_qs.delete()
        except Exception:
            pass
        return redirect('cart_success', key=1)

    return redirect('cart')


def reservation(request):
    branches = Branch.objects.all()

    ctx = {
        'linklar': navbar(index=None),
        'savat_count': Savat.objects.all().count(),
        'branches': branches,
    }

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        branch_id = request.POST.get('branch')
        guests = request.POST.get('guests')
        date = request.POST.get('date')
        time = request.POST.get('time')
        zone = request.POST.get('zone', 'main')
        notes = request.POST.get('notes', '')

        branch_obj = Branch.objects.filter(id=branch_id).first()
        if branch_obj:
            bron = Reservation.objects.create(
                full_name=full_name,
                phone=phone,
                branch=branch_obj,
                guests=guests,
                date=date,
                time=time,
                zone=zone,
                notes=notes
            )

            message = f"""
<b>🍽 Yangi stol bandlovi!</b>

***************
<b>Mijoz:</b> {full_name}
<b>Telefon:</b> {phone}
<b>Filial:</b> {branch_obj.name} ({branch_obj.address})
<b>Sana va vaqt:</b> {date} | {time}
<b>Mehmonlar soni:</b> {guests} kishi
<b>Zal / Zona:</b> {bron.get_zone_display_uz()}
<b>Izoh:</b> {notes if notes else "Yo'q"}
***************
"""
            try:
                send_check_tg(message)
            except Exception:
                pass

            ctx['success'] = "Stolingiz muvaffaqiyatli band qilindi! Tez orada operatorimiz bog'lanadi."
        else:
            ctx['error'] = "Iltimos, mavjud filialni tanlang."

    return render(request, 'reservation.html', ctx)