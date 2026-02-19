from django.shortcuts import render

# Displays the avaiable recipes
def recipe_list(request):
    recipes = [
        {
            # URL to recipe 1
            'name': 'Recipe 1',
            'link': '/recipe/1'  
        },
        {
            # URL to recipe 2 
            'name': 'Recipe 2',
            'link': '/recipe/2'  
        }
    ]
    # Passes the recipe data to templates
    return render(request, 'ledger/recipe_list.html', {
        'recipes': recipes  
    })

# Displays data for recipe 1
def recipe_one(request):
    recipe = {
        'name': 'Recipe 1',
        'ingredients': [
            {'name': 'tomato', 'quantity': '3pcs'},
            {'name': 'onion', 'quantity': '1pc'},
            {'name': 'pork', 'quantity': '1kg'},
            {'name': 'water', 'quantity': '1L'},
            {'name': 'sinigang mix', 'quantity': '1 packet'}
        ]
    }
    
    # Passes the name and ingredients backk
    return render(request, 'ledger/recipe_detail.html', {
        'recipe_name': recipe['name'],        
        'ingredients': recipe['ingredients']  
    })


def recipe_two(request):
    recipe = {
        'name': 'Recipe 2',
        'ingredients': [
            {'name': 'garlic', 'quantity': '1 head'},
            {'name': 'onion', 'quantity': '1pc'},
            {'name': 'vinegar', 'quantity': '1/2cup'},
            {'name': 'water', 'quantity': '1 cup'},
            {'name': 'salt', 'quantity': '1 tablespoon'},
            {'name': 'whole black peppers', 'quantity': '1 tablespoon'},
            {'name': 'pork', 'quantity': '1 kilo'}
        ]
    }

    # Passes the recipe name and ingredients back
    return render(request, 'ledger/recipe_detail.html', {
        'recipe_name': recipe['name'],
        'ingredients': recipe['ingredients']
    })