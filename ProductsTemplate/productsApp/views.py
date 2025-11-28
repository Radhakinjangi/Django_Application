from django.shortcuts import render

# Create your views here.
def electronics(request):
    product_dict={
        'head':"Electronics",
        'product1':"Laptop",
        "product2":"Phone",
        "product3":"Earbads"
    }
    return render(request,'productsApp/products.html',product_dict)

def toys(request):
    product_dict={
        'head':"toys",
        'product1':"Remote car",
        "product2":"Drone",
        "product3":"Rocket"
    }
    return render(request,'productsApp/products.html',product_dict)

def shoes(request):
    product_dict={
        'head':'shoes',
        'product1':"Nike",
        "product2":"Puma",
        "product3":"Rebok"
    }
    return render(request,'productsApp/products.html',product_dict)

def index(request):
    return render(request,'productsApp/index.html')