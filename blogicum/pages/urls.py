from django.urls import path
from . import views
# from debug_toolbar.toolbar import debug_toolbar_urls

app_name = 'pages'

urlpatterns = [
    path('about/', views.about, name='about'),
    path('rules/', views.rules, name='rules'),
]
# + debug_toolbar_urls()
