from django.shortcuts import render, get_object_or_404
from .models import Company, Building

def home(request, company_id=None):
    companies = Company.objects.all()

    selected_company = None
    buildings = Building.objects.all()

    if company_id:
        selected_company = get_object_or_404(Company, id=company_id)
        buildings = Building.objects.filter(company=selected_company)

    context = {
        'companies': companies,
        'buildings': buildings,
        'selected_company': selected_company,
    }

    return render(request, 'main/home.html', context)




def detail(request, building_id: int):
    building = Building.objects.get(id= building_id)

    context = {
        'building': building
    }

    return render(request, 'main/detail.html', context)