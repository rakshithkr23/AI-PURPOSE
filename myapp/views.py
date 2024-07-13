# myapp/views.py

from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import AITool, MostPopular, Article
from django.db.models import Q
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages

def home(request):
    aitools = AITool.objects.all()[:20]
    mostpopular_tools = MostPopular.objects.all()
    articles = Article.objects.all()
    categories = AITool.objects.values_list('category', flat=True).distinct()

    context = {
        'aitools': aitools,
        'mostpopular': mostpopular_tools,
        'articles': articles,
        'categories': categories
    }

    return render(request, 'myapp/main.html', context)

def load_more_aitools(request):
    offset = int(request.GET.get('offset', 0))
    limit = 15
    aitools = AITool.objects.all()[offset:offset + limit]
    aitools_data = []
    for tool in aitools:
        aitools_data.append({
            'tool_name': tool.tool_name,
            'tool_purpose': tool.tool_purpose,
            'category': tool.category,
            'description': tool.description,
            'tool_image_url': tool.tool_image.url,
            'tool_url': tool.tool_url,
        })
    print(aitools_data)  # Debugging line
    return JsonResponse(aitools_data, safe=False)

def search_tools(request):
    query = request.GET.get('query', '')
    
    if query:
        results = AITool.objects.filter(Q(tool_name__icontains=query) | Q(tool_purpose__icontains=query))
    else:
        results = AITool.objects.none()

    return render(request, 'myapp/search_results.html', {'results': results, 'query': query})


def tools_by_category(request, category):
    tools = AITool.objects.filter(category=category)
    categories = AITool.objects.values_list('category', flat=True).distinct()

    context = {
        'tools': tools,
        'category': category,
        'categories': categories,
    }

    return render(request, 'myapp/tools_by_category.html', context)

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'myapp/loginform.html')

def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
        elif User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
        else:
            user = User.objects.create_user(username, email, password)
            user.save()
            messages.success(request, 'Account created successfully')
            return redirect('login')
    return render(request, 'myapp/signup.html')

def terms_and_conditions(request):
    return render(request, 'myapp/terms_and_conditions.html')
