from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_home, name='dashboard_home'),
    path('books/', views.dashboard_books, name='dashboard_books'),
    path('books/add/', views.book_add, name='book_add'),
    path('books/edit/<int:pk>/', views.book_edit, name='book_edit'),
    path('books/delete/<int:pk>/', views.book_delete, name='book_delete'),
    path('orders/', views.dashboard_orders, name='dashboard_orders'),
    path('orders/<int:pk>/', views.dashboard_order_detail, name='dashboard_order_detail'),
    path('orders/<int:pk>/delete/', views.order_delete, name='order_delete'),
    path('orders/<int:pk>/<str:action>/', views.order_action, name='order_action'),
    path('carts/', views.dashboard_carts, name='dashboard_carts'),
    path('carts/remove/<int:item_id>/', views.admin_remove_cart_item, name='admin_remove_cart_item'),
]
