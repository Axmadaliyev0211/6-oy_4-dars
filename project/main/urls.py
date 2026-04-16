from django.urls import path

from .views import home,new_detail,new_by_category

urlpatterns = [
    path('', home, name='home'),
    path('news/<int:new_id>/', new_detail, name='detail'),
    path('categories/<int:category_id>', new_by_category, name='new_by_category')
    
]