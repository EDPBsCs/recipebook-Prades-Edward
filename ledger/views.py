from django.shortcuts import render

# Lists the 2 recipes and links
def recipe_list(request):
    recipes = [
        {
            'name': 'Recipe 1',
            'link': '/recipe/1' 
        },
        {
            'name': 'Recipe 2',
            'link': '/recipe/2' 
        }
    ]

    # passes template for listing
    return render(request, 'ledger/recipe_list.html', {
        'recipes': recipes 
    }
)

# Display recipe 1
def recipe_one(request):
    recipe = {
        'name': 'Recipe 1',
        'ingredients': [
            {
                'name': 'tomato',
                'quantity': '3pcs'
            },
            {
                'name': 'onion', 
                'quantity': '1pc'
            },
            {
                'name': 'pork',
                'quantity': '1kg'
            },
            {
                'name': 'water',
                'quantity': '1L'
            },
            {
                'name': 'sinigang mix',
                'quantity': '1 packet'
            }
        ]
    }

    # sends back info
    return render(request, 'ledger/recipe_detail.html', {
        'recipe_name': recipe['name'],        # Recipe title
        'ingredients': recipe['ingredients']  # Ingredient list
    }
)

# Display recipe 2
def recipe_two(request):
    recipe = {
        'name': 'Recipe 2',
        'ingredients': [
            {
                'name': 'garlic',
                'quantity': '1 head'
            },
            {
                'name': 'onion', 
                'quantity': '1pc'
            },
            {
                'name': 'vinegar',
                'quantity': '1/2cup'
            },
            {
                'name': 'water', 
                'quantity': '1 cup'
            },
            {
                'name': 'salt', 
                'quantity': '1 tablespoon'
            },
            {
                'name': 'whole black peppers', 
                'quantity': '1 tablespoon'
            },
            {
                'name': 'pork', 
                'quantity': '1 kilo'
            }
        ]
    }

    # sends back info
    return render(request, 'ledger/recipe_detail.html', {
        'recipe_name': recipe['name'],
        'ingredients': recipe['ingredients']
    }
)

