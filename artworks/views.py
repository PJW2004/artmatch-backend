from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.db.models import Q, F

from .models import Artwork, Artist, Category, SpaceType
from .forms import ArtworkForm, ArtistForm, ArtworkSearchForm


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff


# ─── Artwork Views ──────────────────────────────────────────

class ArtworkListView(ListView):
    model = Artwork
    template_name = 'artworks/artwork_list.html'
    context_object_name = 'artworks'
    paginate_by = 12

    def get_queryset(self):
        qs = (
            Artwork.objects
            .filter(is_available=True)
            .select_related('artist')
            .prefetch_related('categories', 'recommended_spaces')
        )

        # 검색 (Q 객체 활용)
        q = self.request.GET.get('q')
        if q:
            qs = qs.filter(
                Q(title__icontains=q) |
                Q(artist__name__icontains=q) |
                Q(description__icontains=q) |
                Q(medium__icontains=q)
            )

        # 카테고리 필터
        category = self.request.GET.get('category')
        if category:
            qs = qs.filter(categories__id=category)

        # 공간 유형 필터
        space_type = self.request.GET.get('space_type')
        if space_type:
            qs = qs.filter(recommended_spaces__id=space_type)

        # 분위기 필터
        mood = self.request.GET.get('mood')
        if mood:
            qs = qs.filter(mood=mood)

        # 색감 필터
        color_tone = self.request.GET.get('color_tone')
        if color_tone:
            qs = qs.filter(color_tone=color_tone)

        # 가격 필터
        min_price = self.request.GET.get('min_price')
        if min_price:
            qs = qs.filter(price__gte=min_price)
        max_price = self.request.GET.get('max_price')
        if max_price:
            qs = qs.filter(price__lte=max_price)

        # 정렬
        ordering = self.request.GET.get('ordering', '-created_at')
        valid_orderings = ['-created_at', 'price', '-price', '-views_count']
        if ordering in valid_orderings:
            qs = qs.order_by(ordering)

        return qs.distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_form'] = ArtworkSearchForm(self.request.GET)
        context['categories'] = Category.objects.all()
        context['space_types'] = SpaceType.objects.all()
        context['current_category'] = self.request.GET.get('category', '')
        context['current_space_type'] = self.request.GET.get('space_type', '')
        context['current_mood'] = self.request.GET.get('mood', '')
        context['current_color_tone'] = self.request.GET.get('color_tone', '')
        return context


class ArtworkDetailView(DetailView):
    model = Artwork
    template_name = 'artworks/artwork_detail.html'
    context_object_name = 'artwork'

    def get_queryset(self):
        return Artwork.objects.select_related('artist').prefetch_related('categories', 'recommended_spaces')

    def get(self, request, *args, **kwargs):
        response = super().get(request, *args, **kwargs)
        # 조회수 증가 (F 객체 - race condition 방지)
        Artwork.objects.filter(pk=self.object.pk).update(views_count=F('views_count') + 1)
        return response


class ArtworkCreateView(StaffRequiredMixin, CreateView):
    model = Artwork
    form_class = ArtworkForm
    template_name = 'artworks/artwork_form.html'

    def get_success_url(self):
        return self.object.get_absolute_url()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = '작품 등록'
        return context


class ArtworkUpdateView(StaffRequiredMixin, UpdateView):
    model = Artwork
    form_class = ArtworkForm
    template_name = 'artworks/artwork_form.html'

    def get_success_url(self):
        return self.object.get_absolute_url()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = '작품 수정'
        return context


class ArtworkDeleteView(StaffRequiredMixin, DeleteView):
    model = Artwork
    template_name = 'artworks/artwork_confirm_delete.html'
    success_url = reverse_lazy('artworks:artwork_list')


# ─── Artist Views ───────────────────────────────────────────

class ArtistListView(ListView):
    model = Artist
    template_name = 'artworks/artist_list.html'
    context_object_name = 'artists'
    paginate_by = 12


class ArtistDetailView(DetailView):
    model = Artist
    template_name = 'artworks/artist_detail.html'
    context_object_name = 'artist'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['artworks'] = (
            self.object.artworks
            .filter(is_available=True)
            .prefetch_related('categories')
            .order_by('-created_at')
        )
        return context


class ArtistCreateView(StaffRequiredMixin, CreateView):
    model = Artist
    form_class = ArtistForm
    template_name = 'artworks/artist_form.html'

    def get_success_url(self):
        return self.object.get_absolute_url()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = '작가 등록'
        return context


class ArtistUpdateView(StaffRequiredMixin, UpdateView):
    model = Artist
    form_class = ArtistForm
    template_name = 'artworks/artist_form.html'

    def get_success_url(self):
        return self.object.get_absolute_url()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = '작가 수정'
        return context
