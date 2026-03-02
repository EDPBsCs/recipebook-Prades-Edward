from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse

# model initializations, 200 for length just in case

# Ingredient Model
class Ingredient(models.Model):
    name = models.CharField(max_length=200)
    def __str__(self):
        return self.name
    def get_absolute_url(self):
        return reverse("ingredient_detail", args=[str(self.id)])

# Recipe Model
class Recipe(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("recipe_detail", args=[str(self.id)])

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

# The model for Profile
class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    name = models.CharField(max_length=50) # name, max 50
    short_bio = models.TextField()         # bio with default 255

    def __str__(self):
        return self.name