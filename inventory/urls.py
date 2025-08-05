from django.urls import path
from . import views

urlpatterns = [
    # ========= DASHBOARD =========
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.dashboard, name='dashboard'),

    # ========= EMPLOYEES =========
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/create/', views.employee_create, name='employee_create'),
    path('employees/update/<int:pk>/', views.employee_update, name='employee_update'),
    path('employees/delete/<int:pk>/', views.employee_delete, name='employee_delete'),
    path('employees/<int:employee_id>/assets/', views.employee_assets, name='employee_assets'),
    path('employees/<int:employee_id>/', views.employee_detail, name='employee_detail'),

    # ========= ASSETS =========
    path('assets/', views.asset_list, name='asset_list'),
    path('assets/create/', views.asset_create, name='asset_create'),
    path('assets/update/<int:pk>/', views.asset_update, name='asset_update'),
    path('assets/delete/<int:pk>/', views.asset_delete, name='asset_delete'),

    # ✅ Historique d’un asset
    path('assets/<int:asset_id>/historique/', views.asset_history, name='asset_history'),

    # ========= ASSIGN ASSET =========
    path('assets/<int:asset_id>/assign/', views.assign_asset, name='assign_asset'),
]
