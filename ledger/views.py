from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Recipe
from django.urls import reverse_lazy


class RecipeCreateView(LoginRequiredMixin, CreateView): 
    model = Recipe
    fields = ['name', 'author']
    template_name = "ledger/recipe_form.html"
    success_url = reverse_lazy('recipe_list')

class RecipeListView(ListView):
    model = Recipe
    template_name = "ledger/recipe_list.html"
    context_object_name = "recipes"


class RecipeDetailView(LoginRequiredMixin, DetailView):
    model = Recipe
    template_name = "ledger/recipe_detail.html"