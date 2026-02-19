from django.contrib import admin
from .models import Recipe, RecipeIngredient, Ingredient

# BONUSP OINT 2: admin panel for Recipe with an inline Admin fo rRecipeIngredient
class RecipeIngredientInline(admin.TabularInline):
    model = RecipeIngredient
    extra = 1  # works if i make it this way idk honestly

@admin.register(Recipe)
# BONUS POINT 1: admin panel for Recipe only
class RecipeAdmin(admin.ModelAdmin):
    inlines = [RecipeIngredientInline]

# bandaid for ingredients
@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    pass