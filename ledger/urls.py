from django.urls import path
from . import views

urlpatterns = [

    # MAIN LINK MAKE SURE TO RECONFIRM TO SEE IF IT WORKS
    path('recipes/list/', views.recipe_list, name='recipe_list'),

    # NEW URL CHANGE LINK TO NEW ONE AND DELETE OLD ONEN
    path('recipe/<int:pk>/', views.recipe_detail, name='recipe_detail'),
]
