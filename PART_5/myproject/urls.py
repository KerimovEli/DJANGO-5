from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', lambda request: __import__('django.shortcuts').shortcuts.redirect('polls:index'), name='home'),
    path('polls/', include('polls.urls')),
    path('admin/', admin.site.urls),
]
