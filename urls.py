from django.urls import path
from .views import *

urlpatterns = [
    path('books/', get_books),
    path('books/<int:pk>/', book_detail),
    path('books/add/', add_book),
    path('recommend/<int:pk>/', recommend_books),

    path('summarize/', summarize_book),
    path('ask/', ask_question),
    path('genre/', predict_genre),
]