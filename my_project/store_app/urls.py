from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileListAPiView, RegisterView, LoginView, LogoutView,  UserProfileDetailAPIView, RatingViewSet, CategoryListAPIView, CategoryDetailAPIView,
                    DirectorListAPIView, DirectorDetailAPIView, ActorListAPIView, ActorDetailAPIView, GenreListAPIView, GenreDetailAPIView,
                    CountryListAPIView, CountryDetailAPIView, MovieListAPIView,
                    MovieDetailAPIView, ReviewViewSet, ReviewLikeViewSet,
                    FavoriteViewSet, FavoriteMovieViewSet, HistoryViewSet, )

router = routers.DefaultRouter()
router.register('rating', RatingViewSet)
router.register('reviews', ReviewViewSet)
router.register('reviews-likes', ReviewLikeViewSet)
router.register('favorites', FavoriteViewSet)
router.register('favorite-movies', FavoriteMovieViewSet)
router.register('history', HistoryViewSet)

urlpatterns= [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('userprofile/', UserProfileListAPiView.as_view(), name='userprofile_list'),
    path('userprofile/<int:pk>/', UserProfileDetailAPIView.as_view(), name='userprofile_detail'),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('genre/', GenreListAPIView.as_view(), name='genre_list'),
    path('genre/<int:pk>', GenreDetailAPIView.as_view(), name='genre_detail'),
    path('country/', CountryListAPIView.as_view(), name='country_list'),
    path('country/<int:pk>', CountryDetailAPIView.as_view(), name='country_detail'),
    path('director/', DirectorListAPIView.as_view(), name='director_list'),
    path('director/<int:pk>', DirectorDetailAPIView.as_view(), name='director_detail'),
    path('actor/', ActorListAPIView.as_view(), name='actor_list'),
    path('actor/<int:pk>', ActorDetailAPIView.as_view(), name='actor_detail'),
    path('movie/', MovieListAPIView.as_view(), name='movie_list'),
    path('movie/<int:pk>', MovieDetailAPIView.as_view(), name='movie_detail')


]


