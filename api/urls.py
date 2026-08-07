from django.urls import path
from . import views

urlpatterns = [
    path('list/',views.ProductListView.as_view()),
    path('create/',views.ProductCreateView.as_view()),
    path(f'update/<int:pk>/',views.ProductUpdateView.as_view())
]