from django.shortcuts import render
from django.views.generic import ListView
from .models import Article

def articles_list(request):
    articles = Article.objects.all().prefetch_related(
        'scopes__tag'
    ).order_by('-published_at')
    return render(request, 'articles/news.html', {'object_list': articles})

class ArticlesListView(ListView):
    model = Article
    template_name = 'articles/news.html'
    context_object_name = 'object_list'
    
    def get_queryset(self):
        return Article.objects.all().prefetch_related('scopes__tag')
