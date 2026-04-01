from django.shortcuts import render
from .models import MenuItem

def menu_list(request):
    items = MenuItem.objects.filter(available=True)
    return render(request, 'menus/menu_list.html', {
        'items': items
    })