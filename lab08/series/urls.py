from django.urls import path


from . import views


urlpatterns = [
    path('',views.IndexView.as_view(),name='index'),

    # Series
    path('serie', views.SerieListCreateView.as_view(), name='series'),
    path('serie/<int:pk>', views.SerieRetrieveUpdateDestroyView.as_view()),

    # Categorías
    path('categoria', views.CategoriaListCreateView.as_view(), name='categorias'),
    path('categoria/<int:pk>', views.CategoriaRetrieveUpdateDestroyView.as_view()),
]
