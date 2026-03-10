from django.db.models import Manager
from django.utils.autoreload import run_with_reloader
from rest_framework import serializers

from .models import (UserProfile, Category, Country, Director,
                     Actor, Genre, Movie, MovieLanguages, Moments,
                     Review, ReviewLike, Favorite)

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                   'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user



class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']


class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class UserProfileNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['avatar', 'username']



class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','category_name']




class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']


class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id','country_name']




class DirectorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id', 'director_name']



class ActorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'actor_name']




class GenreListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'genre_name']




class CategoryDetailSerializer(serializers.ModelSerializer):
    genre_category = GenreListSerializer(read_only=True, many=True)
    class Meta:
        model = Category
        fields = ['category_name', 'genre_category']


class MovieListSerializer(serializers.ModelSerializer):
    year = serializers.DateTimeField(format('%Y'))
    country = CountrySerializer(many=True)
    genre = GenreListSerializer(many=True)
    class Meta:
         model = Movie
         fields = ['id', 'movie_image', 'movie_name', 'year', 'country', 'genre']


class GenreDetailSerializer(serializers.ModelSerializer):
    genre_movie = MovieListSerializer(read_only=True, many=True)
    class Meta:
        model = Genre
        fields = ['genre_name']


class ActorDetailSerializer(serializers.ModelSerializer):
    actor_movie = MovieListSerializer(read_only=True, many=True)
    class Meta:
        model = Actor
        fields = ['actor_name', 'actor_image', 'age', 'bio', 'actor_movie']


class CountryDetailSerializer(serializers.ModelSerializer):
    country_movie = MovieListSerializer(read_only=True, many=True)
    class Meta:
        model = Country
        fields = ['country_name', ]


class DirectorDetailSerializer(serializers.ModelSerializer):
    director_movie = MovieListSerializer(read_only=True, many=True)
    class Meta:
        model = Director
        fields = ['director_name','actor_image', 'age', 'bio', 'director_movie']




class MovieLanguagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguages
        fields = ['language', 'video']


class MomentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Moments
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format='%d-%m-%Y %H:%M')
    user = UserProfileNameSerializer
    count_like = serializers.SerializerMethodField()
    class Meta:
        model = Review
        fields = '__all__'


    def get_count_like(self):
        return obj.get_count_like()


class ReviewLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewLike
        fields = '__all__'


class MovieDetailSerializer(serializers.ModelSerializer):
    year = serializers.DateTimeField(format='%d-%m-%Y')
    country = CountrySerializer(many=True)
    genre = GenreListSerializer(many=True)
    director = DirectorListSerializer(many=True)
    actor = ActorListSerializer(many=True)
    language_movie = MovieLanguagesSerializer(read_only=True, many=True)
    avg_rating = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()
    movie_review = ReviewSerializer(read_only=True, Many=True)
    class Meta:
         model = Movie
         fields = ['movie_image', 'movie_trailer', 'movie_name', 'slogan', 'status_movie', 'year',
                   'country', 'director', 'genre', 'types', 'movie_time', 'actor', 'description', 'avg_rating', 'get_count_people', 'movie_review',]

    def  get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_people(selfself, obj):
        return obj.get_count_people()

class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

