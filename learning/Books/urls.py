from django.urls import path
from .views import author_list, BookList

urlpatterns = [
    path('authors/', author_list.as_view(), name='author-list'),
    path('books/', BookList.as_view(), name='book-list'),
]