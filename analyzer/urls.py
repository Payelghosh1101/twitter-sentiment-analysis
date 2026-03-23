from django.urls import path
from . import views

urlpatterns = [
    path('analyze/', views.analyze_text, name='analyze'),  
    path('features/', views.features, name='features'),
    path('about/', views.about, name='about'),
    path('analyze/', views.analyze_text, name='analyze_text'),
    

]
