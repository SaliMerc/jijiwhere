from django.urls import path
from . import views

urlpatterns = [
    path('get-products/', views.GetProductsView.as_view(), name='get_products'),
    path('create-product/', views.CreateProductView.as_view(), name='create_product'),
    path('update-product/<int:product_id>/', views.UpdateProductView.as_view(), name='update_product'),
    path('delete-product/<int:product_id>/', views.DeleteProductView.as_view(), name='delete_product'),
    
    path('get-categories/', views.GetCategoriesView.as_view(), name='get_categories'),
    path('create-category/', views.CreateCategoryView.as_view(), name='create_category'),
    path('update-category/<int:category_id>/', views.UpdateCategoryView.as_view(), name='update_category'),
    path('delete-category/<int:category_id>/', views.DeleteCategoryView.as_view(), name='delete_category'),
]