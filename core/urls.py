from django.urls import path
from core.views import home, demo, sebet, dag_bike, index ,bike_list, bike_detail, bike_edit, bike_delete, login_wiew , register, əlaqə , kredit

urlpatterns = [
    path('', home, name='home'),
    path('demo/', demo, name='demo'),
    path('sebet/', sebet, name='sebet'),
    path('dag_bike/', dag_bike, name='dagbike'),
    path('index/', index, name='index'),
    path('bike_list/', bike_list, name='bike_list'),
    path('bike/<int:bike_id>/', bike_detail, name='bike_detail'),
    path('bike/<int:bike_id>/edit/', bike_edit, name='bike_edit'),
    path('bike/<int:bike_id>/delete/', bike_delete, name='bike_delete'),
    path('login/', login_wiew, name='login'),
    path('register/', register, name='register'),  
    path('əlaqə/', əlaqə, name='contact'), 
    path('kredit/', kredit, name='credit'),
]