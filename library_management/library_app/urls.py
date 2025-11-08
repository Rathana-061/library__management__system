# from django.contrib import admin
from django.urls import path
# from . import views
from . import views

urlpatterns = [
    path('', views.SpaceLoginView.as_view(), name='login'),
    path('dashboard/', views.home,name='dashboard'),
    

    # book
    path('books', views.book_list, name='book_list'),
    path('add_book/', views.add_book, name='add_book'),
    path('edit_book/<int:pk>/', views.edit_book, name='edit_book'),
    path('delete_book/<int:pk>/', views.delete_book, name='delete_book'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
    # path('book_borrow/<int:book_id>/', views.borrow_book, name='borrow_book'),

    
    # Member
    path('members/', views.member_list, name='member_list'),
    path('members/add/', views.add_member, name='add_member'),
    path('members/edit/<int:pk>/', views.edit_member, name='edit_member'),
    path('members/delete/<int:pk>/', views.delete_member, name='delete_member'),
    path('members/<int:pk>/', views.member_detail, name='member_detail'),
    
    
    # Login
    
    path('register/', views.RegisterView.as_view(), name='register'),
]