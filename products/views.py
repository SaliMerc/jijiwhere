from rest_framework.views import APIView

from rest_framework.throttling import ScopedRateThrottle, AnonRateThrottle, UserRateThrottle
from django.core.cache import cache

from products.serializers import *
from .models import Product
from .serializers import ProductSerializer
from rest_framework.response import Response

from rest_framework.permissions import AllowAny, IsAuthenticated

from .pagination import JijiWherePagination

class CreateCategoryView(APIView):
    permission_classes = [AllowAny]
    serializer_class = CategorySerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'uploads'
    
    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Category created successfully", 
                "data": serializer.data
                })
        return Response({
            "message": "Failed to create category", 
            "errors": serializer.errors
        })
        
class GetCategoriesView(APIView):
    permission_classes = [AllowAny]
    serializer_class = CategorySerializer
    throttle_classes = [AnonRateThrottle, UserRateThrottle]
    
    def get(self, request):
        cache_key = f"categories_list_{request.get_full_path()}"
        cached_response = cache.get(cache_key)

        if cached_response:
            return Response(cached_response)

        categories = Category.objects.order_by('-created_at')
        
        paginator = JijiWherePagination()
        paginated_categories = paginator.paginate_queryset(categories, request, view=self)
        
        serializer = CategorySerializer(paginated_categories, many=True)
        
        response_data = paginator.get_paginated_response({
            "message": "Categories retrieved successfully", 
            "data": serializer.data
        }).data 
        
        cache.set(cache_key, response_data, timeout=60*5)

        return Response(response_data)
        
class UpdateCategoryView(APIView):
    permission_classes = [AllowAny]
    serializer_class = CategorySerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'uploads'
    
    def patch(self, request, category_id):
        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return Response({
                "message": "Category not found"
            })
        
        serializer = CategorySerializer(category, data=request.data, partial=True)
        if serializer.is_valid():
            update_fields = list(request.data.keys())
            if 'updated_at' not in update_fields:
                update_fields.append('updated_at')
                
            serializer.save(update_fields=update_fields)
            return Response({
                "message": "Category updated successfully", 
                "data": serializer.data
                })
        return Response({
            "message": "Failed to update category", 
            "errors": serializer.errors
        })

class DeleteCategoryView(APIView):
    permission_classes = [AllowAny]
    serializer_class = CategorySerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'uploads'
    
    def delete(self, request, category_id):
        try:
            category = Category.objects.get(id=category_id)
            category.delete()
            return Response({
                "message": "Category deleted successfully"
            })
        except Category.DoesNotExist:
            return Response({
                "message": "Category not found"
            })

class GetProductsView(APIView):
    permission_classes = [AllowAny]
    throttle_classes = [AnonRateThrottle, UserRateThrottle]
    serializer_class = ProductSerializer
    
    def get(self, request):
        cache_key = f"product_list_{request.get_full_path()}"
        cached_data = cache.get(cache_key)

        if cached_data:
            return Response(cached_data)

        products = Product.objects.select_related('category').order_by('-created_at')
        
        paginator = JijiWherePagination()
        paginated_products = paginator.paginate_queryset(products, request, view=self)
        
        serializer = ProductSerializer(paginated_products, many=True)
        
        response_data = paginator.get_paginated_response({
            "message": "Products retrieved successfully", 
            "data": serializer.data
        }).data

        cache.set(cache_key, response_data, timeout=60*5)

        return Response(response_data)
    
class CreateProductView(APIView):
    permission_classes = [AllowAny]
    serializer_class = ProductSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'uploads'
    
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Product created successfully", 
                "data": serializer.data
                })
        return Response({
            "message": "Failed to create product", 
            "errors": serializer.errors
        })
        
class UpdateProductView(APIView):
    permission_classes = [AllowAny]
    serializer_class = ProductSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'uploads'

    def patch(self, request, product_id):
        try:
            product = Product.objects.select_related('category').get(id=product_id)
        except Product.DoesNotExist:
            return Response({
                "message": "Product not found"
                })
        
        serializer = ProductSerializer(product, data=request.data, partial=True)
        
        if serializer.is_valid():
            update_fields = list(request.data.keys())
            if 'updated_at' not in update_fields:
                update_fields.append('updated_at')
                
            serializer.save(update_fields=update_fields)
            
            return Response({
                "message": "Product updated successfully", 
                "data": serializer.data
            })

        return Response({
            "message": "Failed to update product", 
            "errors": serializer.errors
        })
        
class DeleteProductView(APIView):
    permission_classes = [AllowAny]
    serializer_class = ProductSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'uploads'
    
    def delete(self, request, product_id):
        try:
            product = Product.objects.get(id=product_id)
            product.delete()
            return Response({
                "message": "Product deleted successfully"
            })
        except Product.DoesNotExist:
            return Response({
                "message": "Product not found"
            })