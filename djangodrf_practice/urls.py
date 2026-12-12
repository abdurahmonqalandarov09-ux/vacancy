from django.urls import path
from .views import *

urlpatterns = [
    path('registration/', registration, name='reg'),
    path('login/', login_user, name='login'),
    path('logout/', logout_user, name='logout'),
    path('create_category/', create_category, name='create_categiry'),
    path('read_category/', read_category, name='read_category'),
    path('delete_category/<int:id>/', delete_category, name='delete_category'),
    path('create_vacancy/', create_vacancy, name='create_vacancy'),
    path('read_vacancy/', read_vacancy, name='read_vacancy'),
    path('update_vacancy/<int:id>/', update_vacancy, name='update_vacancy'),
    path('delete_vacancy/<int:id>/', delete_vacancy, name='delete_vacancy')
]
