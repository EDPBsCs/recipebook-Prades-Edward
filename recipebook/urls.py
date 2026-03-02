from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('ledger.urls')), # MAIN ROUTE

    path('accounts/', include('django.contrib.auth.urls')), # MAIN ISSUE
]