from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

# model initializations, 200 for length just in case

# The model for Profile
class Profile(models.Model):

    user = models.OneToOneField( # 1-2-1 to User
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    name = models.CharField(max_length=50) # name with max 50 characters
    short_bio = models.TextField()         # short bio with default 255

    def __str__(self):
        return self.name

# Recipe Model (UPDATED)
class Recipe(models.Model):
    name = models.CharField(max_length=255)

    author = models.ForeignKey( # FIXED FK for profile
        Profile,
        on_delete=models.CASCADE,
        related_name='recipes',
        default="Anonymous",
        null=True,
        blank=True
    )

    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse(
            'recipe_detail',
            kwargs={'pk': self.pk}
        )
    
# Ingredient Model
class Ingredient(models.Model):
    name = models.CharField(max_length=200)
    def __str__(self):
        return self.name
    def get_absolute_url(self):
        return reverse("ingredient_detail", args=[str(self.id)])

# The model for the contents
class RecipeIngredient(models.Model):
    quantity = models.CharField(max_length=100)
    ingredient = models.ForeignKey(
        Ingredient,
        on_delete=models.CASCADE,
        related_name="recipe"
    )
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE,
        related_name="Ingredients"
    )

    def __str__(self):
        return f"{self.quantity} of {self.ingredient.name}"

