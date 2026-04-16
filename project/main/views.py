from django.shortcuts import render
from django.http import HttpRequest,HttpResponse
from .models import Category,New





def home(request: HttpRequest):
    categories = Category.objects.all()
    news = New.objects.all()
    context = {
        'categories': categories,
        'news': news,
        'title': 'Yangiliklar'
    }
    return render(request, 'main/index.html', context)


def new_detail(request, new_id):
    new = New.objects.get(id=new_id)
    context = {
                'new': new,
                'title': new.name,
            }
            
    return render(request, 'main/detail.html', context)
    #return HttpResponse('Bunday car mavjud emas', status=404)
    
    
def new_by_category(request, category_id):
    categories = Category.objects.all()
    category = Category.objects.get(id=category_id)
    news = New.objects.filter(category_id=category_id)
    
    
    context = {
        'categories': categories,
        'news': news,
        'title': category.name
    }
    
    return render(request, 'main/index.html', context)




