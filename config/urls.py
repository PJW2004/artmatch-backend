from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

from artworks.models import Artwork, SpaceType

class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['latest_artworks'] = (
            Artwork.objects
            .filter(is_available=True)
            .select_related('artist')
            .order_by('-created_at')[:8]
        )
        context['popular_artworks'] = (
            Artwork.objects
            .filter(is_available=True)
            .select_related('artist')
            .order_by('-views_count')[:4]
        )
        context['space_types'] = SpaceType.objects.all()
        return context

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomeView.as_view(), name='home'),
    path('accounts/', include('accounts.urls')),
    path('artworks/', include('artworks.urls')),
    path('orders/', include('orders.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
