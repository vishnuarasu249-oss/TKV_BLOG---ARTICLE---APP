from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import ArticleModel

def home_view(request):
    if request.user.is_authenticated:
        # User specific: user only sees their own articles
        articles = ArticleModel.objects.filter(user=request.user).order_by('-created_at')
    else:
        articles = ArticleModel.objects.none()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')
            
        title = request.POST.get('title')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        if title and description:
            ArticleModel.objects.create(
                user=request.user,
                title=title,
                description=description,
                image=image
            )
            return redirect('home')

    return render(request, 'home.html', {'articles': articles})
# ----------------------------------------------------------------------------
def read_view(request, pk): #6
    article = get_object_or_404(ArticleModel, id=pk) # Article.objects.get(id=pk)
    return render(request, 'read.html', {'article': article})

@login_required(login_url='login')
def delete_article_view(request, pk):
    article = get_object_or_404(ArticleModel, id=pk, user=request.user)
    article.delete()
    return redirect('home')

def about_view(request):
    return render(request, 'about.html')

def news_view(request):
    return render(request, 'news.html')

def event_view(request):
    return render(request, 'event.html')
