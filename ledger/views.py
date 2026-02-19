from django.shortcuts import render, get_object_or_404
from .models import Recipe

# Displays the recipe list in the DB
def recipe_list(request):

    # retrieve all Recipe objects
    recipes = Recipe.objects.all()

    # Sends the recipes to the template
    return render(request, "ledger/recipe_list.html", {"recipes": recipes})

# details papge of the recipe
def recipe_detail(request, pk):

    # gets recipe
    recipe = get_object_or_404(Recipe, pk=pk)

    # Sendd recipe object to template
    return render(
        request,
        "ledger/recipe_detail.html",
        {"recipe": recipe},
    )