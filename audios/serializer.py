from rest_framework import serializers

from audios.models import Album, Categoris, Music, Music_File, Poster, Collections


class Categories_serializer_(serializers.ModelSerializer):
    class Meta:
        model = Categoris
        fields = [
            'genres'
        ]

class Categoris_serializer(serializers.Serializer):
    genres = serializers.CharField()
    

class Album_serializer(serializers.Serializer):
    name = serializers.CharField()
    
class Music_Serializer(serializers.Serializer):
    title = serializers.CharField()
    categoris = Categoris_serializer()  
    album = Album_serializer()
    
class Artist_Serializer(serializers.Serializer):
    name = serializers.CharField()
    # music = serializers.RelatedField(read_only=True)
    # music = Music_Serializer(source='music')
    
    
class Music_Serializer_1(serializers.ModelSerializer):
    artist = serializers.PrimaryKeyRelatedField(read_only=True, many=True)
    class Meta:
        model = Music
        fields =  [
            'title',
            'categoris',
            'album',
            'futured',  
            'artist' 
        ]
   
class futured_serializer(serializers.Serializer):
    music = Music_Serializer_1()
    artist = Artist_Serializer()
    upload_date = serializers.DateTimeField()
    
class Music_Serializer_(serializers.ModelSerializer):
    # futured = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    # info = serializers.CharField(source = 'title')
    # artist = serializers.PrimaryKeyRelatedField(read_only=True, many=True)
    # futured = futured_serializer(read_only=True, many=True)
    poster_url = serializers.HyperlinkedIdentityField(
        view_name = 'poster',
        lookup_field = 'pk'
    )
    play = serializers.HyperlinkedIdentityField(
        view_name = 'playMusic',
        lookup_field = 'pk'
    )
    categoris = serializers.CharField(source='categoris.genres', read_only=False)
    album = serializers.CharField(source='album.name', read_only=True)
    #TODO soa as include the field even if it is null
    categoris = serializers.CharField(allow_null=True, required=False,)
    album = serializers.CharField(allow_null=True, required=False,)
    class Meta:
        model = Music
        fields =  [
            'name',
            'categoris',
            'album',
            # 'futured',
            # 'artist'
            'play',
            'poster_url',
            # 'poster'
        ]
        

class poster_serializer(serializers.ModelSerializer):
    class Meta:
        model = Poster
        fields = [
            'poster'
        ]

class Album_Serializer_(serializers.ModelSerializer):
    # poster_releated = poster_serializer(read_only=True,)
    to_music = serializers.HyperlinkedIdentityField(
        view_name = 'album_to_music',
        lookup_field = 'pk'
    )
    poster = serializers.HyperlinkedIdentityField(
        view_name = 'album_poster',
        lookup_field = 'pk'
    )
    class Meta:
        model = Album
        fields = [
            'name',
            'poster',
            'to_music'
        ]

class Collections_Serializer_(serializers.ModelSerializer):
    categoris = serializers.CharField(source = 'categoris.genres')
    to_musics = serializers.HyperlinkedIdentityField(
        view_name = 'collection_musics',
        lookup_field = 'pk'
    )
    poster = serializers.HyperlinkedIdentityField(
        view_name = 'collection_poster',
        lookup_field = 'pk'
    )
    count = serializers.SerializerMethodField(read_only=True)
    class Meta:
        model = Collections
        fields=[
            'name',
            'categoris',
            'to_musics',
            'poster',
            'count'
        ]
    def get_count(self, obj):
        count = obj.music.all().count()
        return count
    
class Music_File_Serializer_(serializers.ModelSerializer):
    class Meta:
        model = Music_File
        fields='__all__'