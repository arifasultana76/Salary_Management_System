from django.shortcuts import render
from .models import *

def course(req):
    all_data=ProjectModel.objects.all()

    data=req.GET.get('status')
    print(data)

    if data:
        product=ProjectModel.objects.filter(status=data)
    else:
        product=ProjectModel.objects.all()

    print(product)

    context ={
        'all_data': all_data,
        'product': product,
        'data': data,
    }
    return render(req,'home.html',context)
