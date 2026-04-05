from django.urls import path
from .views import home, detail


urlpatterns = [
    path('', home, name='home'),
    path('company/<int:company_id>/', home, name='company'),
    path('building/<int:building_id>/', detail, name='detail')
]

