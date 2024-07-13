from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('terms/', views.terms_and_conditions, name='terms_and_conditions'),
    path('home', views.home, name='home'),
    path('load-more-aitools/', views.load_more_aitools, name='load_more_aitools'),  # Correct URL pattern
    path('category/<str:category>/', views.tools_by_category, name='tools_by_category'),
    path('search/', views.search_tools, name='search_tools'),
]
