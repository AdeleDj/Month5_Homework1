from django.urls import path
from . import views
from .constants import LIST_CREATE, RETRIEVE_UPDATE_DESTROY


urlpatterns = [
    path('categories/', views.CategoryViewSet.as_view(LIST_CREATE)),
    path('categories/<int:id>/', views.CategoryViewSet.as_view(RETRIEVE_UPDATE_DESTROY)),   
    path('products/', views.ProductListCreateAPIView.as_view()),
    path('products/<int:id>/', views.ProductDetailAPIView.as_view()),
    path('reviews/', views.ReviewListCreateAPIView.as_view()),
    path('reviews/<int:id>/', views.ReviewDetailAPIView.as_view()),
]