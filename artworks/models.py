from django.db import models
from django.urls import reverse


class SpaceType(models.Model):
    """공간 유형 (거실, 사무실, 카페 등)"""
    name = models.CharField('공간 유형', max_length=50, unique=True)
    description = models.TextField('설명', blank=True)
    icon = models.CharField(
        'Bootstrap 아이콘', max_length=50, blank=True,
        help_text='Bootstrap Icons 클래스명 (예: bi-house)',
    )

    class Meta:
        verbose_name = '공간 유형'
        verbose_name_plural = '공간 유형'
        ordering = ['name']

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField('카테고리명', max_length=100, unique=True)
    description = models.TextField('설명', blank=True)

    class Meta:
        verbose_name = '카테고리'
        verbose_name_plural = '카테고리'
        ordering = ['name']

    def __str__(self):
        return self.name


class Artist(models.Model):
    name = models.CharField('이름', max_length=100)
    bio = models.TextField('소개', blank=True)
    photo = models.ImageField('사진', upload_to='artists/', blank=True)
    email = models.EmailField('이메일', blank=True)
    created_at = models.DateTimeField('등록일', auto_now_add=True)

    class Meta:
        verbose_name = '작가'
        verbose_name_plural = '작가'
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('artworks:artist_detail', kwargs={'pk': self.pk})


class Artwork(models.Model):
    title = models.CharField('작품명', max_length=200)
    artist = models.ForeignKey(
        Artist, on_delete=models.CASCADE,
        related_name='artworks', verbose_name='작가'
    )
    categories = models.ManyToManyField(
        Category, related_name='artworks',
        blank=True, verbose_name='카테고리'
    )
    recommended_spaces = models.ManyToManyField(
        SpaceType, related_name='artworks',
        blank=True, verbose_name='추천 공간',
    )

    MOOD_CHOICES = [
        ('modern', '모던'),
        ('warm', '따뜻한'),
        ('minimal', '미니멀'),
        ('natural', '자연적'),
        ('intense', '강렬한'),
        ('calm', '차분한'),
    ]
    mood = models.CharField(
        '분위기', max_length=20, choices=MOOD_CHOICES,
        blank=True,
    )

    COLOR_TONE_CHOICES = [
        ('warm', '따뜻한 톤'),
        ('cool', '차가운 톤'),
        ('mono', '모노톤'),
        ('colorful', '다채로운'),
    ]
    color_tone = models.CharField(
        '색감', max_length=20, choices=COLOR_TONE_CHOICES,
        blank=True,
    )

    description = models.TextField('설명', blank=True)
    image = models.ImageField('이미지', upload_to='artworks/')
    price = models.DecimalField('판매가', max_digits=12, decimal_places=0)
    rental_price = models.DecimalField('월 렌탈가', max_digits=10, decimal_places=0)
    width = models.PositiveIntegerField('가로(cm)', null=True, blank=True)
    height = models.PositiveIntegerField('세로(cm)', null=True, blank=True)
    medium = models.CharField('재료', max_length=100, blank=True, help_text='유화, 수채화, 아크릴 등')
    year_created = models.PositiveIntegerField('제작연도', null=True, blank=True)
    is_available = models.BooleanField('판매가능', default=True)
    views_count = models.PositiveIntegerField('조회수', default=0)
    created_at = models.DateTimeField('등록일', auto_now_add=True)
    updated_at = models.DateTimeField('수정일', auto_now=True)

    class Meta:
        verbose_name = '작품'
        verbose_name_plural = '작품'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.title} - {self.artist.name}'

    def get_absolute_url(self):
        return reverse('artworks:artwork_detail', kwargs={'pk': self.pk})

    @property
    def size_display(self):
        if self.width and self.height:
            return f'{self.width} x {self.height} cm'
        return ''
