from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # === Accueil ===
    path('', views.accueil, name='accueil'),

    # === Auth ===
    path('login/', auth_views.LoginView.as_view(template_name='series/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),

    # === Series ===
    path('bibliotheque/', views.serie_list, name='serie_list'),
    path('serie/<int:pk>/', views.serie_detail, name='serie_detail'),
    path('serie/ajouter/', views.serie_create, name='serie_create'),
    path('serie/<int:pk>/modifier/', views.serie_update, name='serie_update'),
    path('serie/<int:pk>/supprimer/', views.serie_delete, name='serie_delete'),
    path('serie/<int:pk>/progression/', views.serie_progression, name='serie_progression'),
    path('progression/', views.ma_progression, name='ma_progression'),

]
