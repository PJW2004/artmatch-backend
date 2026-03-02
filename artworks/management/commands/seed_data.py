"""
샘플 데이터 생성 커맨드.

사용법: python manage.py seed_data
"""
import random

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

from artworks.models import Category, Artist, Artwork, SpaceType
from orders.models import Order


class Command(BaseCommand):
    help = '개발용 샘플 데이터를 생성합니다.'

    def handle(self, *args, **options):
        self.stdout.write('샘플 데이터 생성을 시작합니다...')

        # 공간 유형
        space_types_data = [
            {'name': '거실', 'description': '가족이 함께하는 편안한 공간', 'icon': 'bi-house'},
            {'name': '사무실', 'description': '집중과 영감이 필요한 업무 공간', 'icon': 'bi-building'},
            {'name': '카페', 'description': '분위기 있는 카페 인테리어', 'icon': 'bi-cup-hot'},
            {'name': '병원 대기실', 'description': '안정감을 주는 의료 공간', 'icon': 'bi-hospital'},
            {'name': '호텔', 'description': '고급스러운 숙박 공간', 'icon': 'bi-door-open'},
            {'name': '복도/현관', 'description': '첫인상을 결정짓는 통행 공간', 'icon': 'bi-door-closed'},
            {'name': '레스토랑', 'description': '식사와 어울리는 감각적 공간', 'icon': 'bi-shop'},
            {'name': '침실', 'description': '편안한 휴식을 위한 개인 공간', 'icon': 'bi-moon'},
        ]
        space_types = []
        for data in space_types_data:
            st, created = SpaceType.objects.get_or_create(
                name=data['name'],
                defaults={'description': data['description'], 'icon': data['icon']},
            )
            space_types.append(st)
            if created:
                self.stdout.write(f'  공간 유형 생성: {data["name"]}')

        # 카테고리
        category_names = ['회화', '판화', '사진', '조각', '드로잉', '미디어아트', '설치미술']
        categories = []
        for name in category_names:
            cat, created = Category.objects.get_or_create(
                name=name,
                defaults={'description': f'{name} 카테고리'},
            )
            categories.append(cat)
            if created:
                self.stdout.write(f'  카테고리 생성: {name}')

        # 작가
        artists_data = [
            {'name': '김현수', 'bio': '서울 기반의 현대 회화 작가. 추상적 형태와 색채의 조화를 탐구합니다.', 'email': 'kim.hs@example.com'},
            {'name': '이서연', 'bio': '자연에서 영감을 받은 수채화와 판화 작품을 제작합니다.', 'email': 'lee.sy@example.com'},
            {'name': '박민준', 'bio': '도시 풍경과 일상의 순간을 포착하는 사진 작가입니다.', 'email': 'park.mj@example.com'},
            {'name': '최예진', 'bio': '전통 한국화의 기법을 현대적으로 재해석하는 작가입니다.', 'email': 'choi.yj@example.com'},
            {'name': '정우성', 'bio': '금속과 나무를 소재로 한 조각 작품을 선보입니다.', 'email': 'jung.ws@example.com'},
        ]
        artists = []
        for data in artists_data:
            artist, created = Artist.objects.get_or_create(
                name=data['name'],
                defaults={'bio': data['bio'], 'email': data['email']},
            )
            artists.append(artist)
            if created:
                self.stdout.write(f'  작가 생성: {data["name"]}')

        # 작품
        mediums = ['캔버스에 유화', '캔버스에 아크릴', '종이에 수채화', '판화', '디지털 프린트', '혼합 매체', '종이에 연필']
        moods = ['modern', 'warm', 'minimal', 'natural', 'intense', 'calm']
        color_tones = ['warm', 'cool', 'mono', 'colorful']
        artwork_titles = [
            '봄의 시작', '도시의 밤', '고요한 아침', '흐르는 시간', '빛과 그림자',
            '바람의 노래', '숲속의 길', '파란 하늘 아래', '추억의 거리', '새벽빛',
            '가을 풍경', '바다의 소리', '꽃이 피는 계절', '달빛 산책', '오후의 햇살',
            '비 오는 날', '겨울 정원', '붉은 노을', '초록빛 언덕', '하얀 캔버스',
        ]

        for i, title in enumerate(artwork_titles):
            artist = artists[i % len(artists)]
            if not Artwork.objects.filter(title=title, artist=artist).exists():
                artwork = Artwork.objects.create(
                    title=title,
                    artist=artist,
                    description=f'{artist.name} 작가의 작품 "{title}". 독특한 시각으로 포착한 순간을 담아냈습니다.',
                    price=random.choice([500000, 800000, 1200000, 1500000, 2000000, 3000000, 5000000]),
                    rental_price=random.choice([30000, 50000, 80000, 100000, 150000]),
                    width=random.randint(30, 150),
                    height=random.randint(30, 150),
                    medium=random.choice(mediums),
                    year_created=random.randint(2020, 2026),
                    views_count=random.randint(0, 500),
                    mood=random.choice(moods),
                    color_tone=random.choice(color_tones),
                )
                artwork.categories.add(random.choice(categories))
                if random.random() > 0.5:
                    artwork.categories.add(random.choice(categories))
                # 추천 공간 1~3개 랜덤 할당
                artwork.recommended_spaces.add(*random.sample(space_types, random.randint(1, 3)))
                self.stdout.write(f'  작품 생성: {title} ({artist.name})')

        # 테스트 사용자
        if not User.objects.filter(username='testuser').exists():
            User.objects.create_user(
                username='testuser',
                email='test@example.com',
                password='testpass123!',
            )
            self.stdout.write('  테스트 사용자 생성: testuser / testpass123!')

        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@example.com',
                password='admin123!',
            )
            self.stdout.write('  관리자 생성: admin / admin123!')

        self.stdout.write(self.style.SUCCESS('\n샘플 데이터 생성이 완료되었습니다!'))
        self.stdout.write(f'  공간 유형: {SpaceType.objects.count()}개')
        self.stdout.write(f'  카테고리: {Category.objects.count()}개')
        self.stdout.write(f'  작가: {Artist.objects.count()}명')
        self.stdout.write(f'  작품: {Artwork.objects.count()}점')
        self.stdout.write(f'  사용자: {User.objects.count()}명')
