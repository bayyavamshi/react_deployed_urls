from django.urls import path
from . import views

urlpatterns = [
    path('posts/', views.get_posts),
    path('posts/create/', views.create_post),
    path('posts/update/<int:id>/', views.update_post),
    path('posts/delete/<int:id>/', views.delete_post),
]
