from django.shortcuts import render, get_object_or_404
from .models import Recipe
from django.contrib.auth.decorators import login_required

# Displays the recipe list in the DB
def recipe_list(request):

    # retrieve all Recipe objects
    recipes = Recipe.objects.all()

    # Sends the recipes to the template (FIXED)
    return render(request, "ledger/recipe_list.html", {"recipes": recipes})

# details papge of the recipe
def recipe_detail(request, pk):

    # gets recicpe
    recipe = get_object_or_404(Recipe, pk=pk)

    # Send recipe object to template (Finally works)
    return render(
        request,
        "ledger/recipe_detail.html",
        {"recipe": recipe},
    )

# redirects to login until logged in
@login_required
def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    return render(
        request,
        'ledger/recipe_detail.html',
        {'recipe': recipe}
    )