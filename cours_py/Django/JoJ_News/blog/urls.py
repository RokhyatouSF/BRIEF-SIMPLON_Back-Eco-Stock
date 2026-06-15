from django.urls import path
from .views import ArticleListView,CategorieListView,ArticleDetailView

urlpatterns = [
    path('',ArticleListView.as_view(),name='Liste_article'),
    path('categorie/',CategorieListView.as_view(),name='Liste_categorie'),
    path('<int:pk>',ArticleDetailView.as_view(),name='detail_article'),
    # path('commentaire/<int:pk>', CommentaireAdd.as_view(), name='commentaire')
]
