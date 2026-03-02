from django.urls import path
from . import views

app_name = 'artworks'

urlpatterns = [
    # Artworks
    path('', views.ArtworkListView.as_view(), name='artwork_list'),
    path('<int:pk>/', views.ArtworkDetailView.as_view(), name='artwork_detail'),
    path('create/', views.ArtworkCreateView.as_view(), name='artwork_create'),
    path('<int:pk>/update/', views.ArtworkUpdateView.as_view(), name='artwork_update'),
    path('<int:pk>/delete/', views.ArtworkDeleteView.as_view(), name='artwork_delete'),
    # Artists
    path('artists/', views.ArtistListView.as_view(), name='artist_list'),
    path('artists/<int:pk>/', views.ArtistDetailView.as_view(), name='artist_detail'),
    path('artists/create/', views.ArtistCreateView.as_view(), name='artist_create'),
    path('artists/<int:pk>/update/', views.ArtistUpdateView.as_view(), name='artist_update'),
]
