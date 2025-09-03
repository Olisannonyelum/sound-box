# from django.shortcuts import render
from django.http import Http404
from django.http.response import FileResponse
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework import generics 
from rest_framework.decorators import api_view
from rest_framework import views ,mixins
from audios.models import Album, Categoris, Collections, Music, Music_File
from audios.serializer import (Album_Serializer_, 
    Album_serializer, 
    Collections_Serializer_, Music_File_Serializer_, 
    Music_Serializer, 
    Music_Serializer_ ,
    Categories_serializer_,
    )


# Create your views here.

@api_view(['GET'])
def get_music(request):
    instance = Music.objects.get(id=4)
    # print(instance)
    collect = Music_Serializer_(instance, context={'request':request})
    print(collect.is_valid)
    
    return Response(collect.data);


class List_Categories(generics.ListAPIView):
    serializer_class = Categories_serializer_
    queryset = Categoris.objects.all()
    lookup_field = 'pk'

    
##todo>> the general search view
class SearchView(views.APIView):
    """
    this serch is such that can handle the following
        - search album
        - search music by artist
        - search 
    """
    def get(self, request, *args, **kwargs,):
        search_params = request.GET.get('search')
        ##! this is searching by number with time i search with word
        print(search_params)
        instance = Music.objects.get(id=search_params)
        Serializer_instance = Music_Serializer_(instance,).data
        print(Serializer_instance)
        return Response(Serializer_instance)
        

class List_Album(generics.ListAPIView):
    queryset = Album.objects.all()
    # print(dir(Album.objects.get(id=1)))
    serializer_class = Album_Serializer_
    lookup_field = 'pk'


##todo >> this view list all the music in an album
class From_Album_TO_Music(generics.ListAPIView):
    queryset = Music.objects.all()
    serializer_class = Music_Serializer_
    
    def get_queryset(self):
        qs = super().get_queryset()
        # self.queryset.filter
        result = qs.filter(album_id=self.kwargs['pk'])
        # # print('this is the  ID of the album', self.kwargs['pk'])
        # print('this is it',self.get_object())
        
        return result


class From_Music_To_It_Album_List(generics.GenericAPIView):
    ##todo : this view will redirect you to the album that 
    # this paticular album this music belong to if there is 
    # any if not send a massage back to indicate not available
    
    pass



    



class Retrieve_Album(generics.RetrieveAPIView):
    pass

##todo >> list all the music in a categorie
class Categorie_Music_List(generics.ListAPIView):
    serializer_class = Music_Serializer_
    queryset = Categoris.objects.all()
    lookup_field = 'pk'
    
    def get(self, request, *args, **kwargs):
        genre = request.GET.get('genre')
        obj = self.queryset.model
        print('...............',genre)
        try:
            (instance := obj.objects.get(genres = genre))
            print(instance)
            qs = instance.music.all()
            data_ = self.serializer_class(qs, many=True, context={'request':self.request}).data
            return Response(data_)
        except:
            return Response({'error':'No categoris found'})
        pass





# class HomePage(views.APIView):
#     '''
#     this will be the home page that will display album on the top and 
#     quik music on the buttom, and this will be base of latest release
#     '''
#     music_serializer_class = Music_Serializer_
#     album_serializer_class = Album_Serializer_
#     album_querySET = Album.objects.all()
#     music_querySET = Music.objects.all()
#     # context = {}
#     def get(self, request, *args, **kwargl):
#         musicDATA = self.music_serializer_class(self.music_querySET, many=True, context={'request': self.request}).data
#         albumDATA = self.album_serializer_class(self.album_querySET, many=True, context={'request': self.request}).data
#         mergeDATA = {
#             'Album': albumDATA,
#             'Music': musicDATA #? specifie the range of music to be display, in our case are 10
#         }
#         return Response(mergeDATA)
        
        # pass 
class Retrieve_Music(generics.ListAPIView):
    pass

class List_Music(generics.ListAPIView):
    serializer_class = Music_Serializer_
    queryset = Music.objects.all()
    lookup_field = 'pk'

class List_Collection(generics.ListAPIView):
    
    serializer_class = Collections_Serializer_
    queryset = Collections.objects.all()
    lookup_field = 'pk'
    # model1 = Collections

    

class Collection_music(views.APIView):
    def get(self, request, **kwargs,):
        instance = get_object_or_404(Collections, id=self.kwargs['pk'])
        qs = instance.music.all()
        data = Music_Serializer_(qs, many=True, context = {'request':self.request}).data
        return Response(data,)


##todo :: this view is to provide poster for the collection and this poster is the poster of the first music poster 
# from django.core.exceptions import EmptyResultSet
class CollectionPosterRender(views.APIView):
    def get(self, request, pk):
        try:
            instance = Collections.objects.get(pk=pk)
            first_music = instance.music.all().first()
            
            print('.....................;', first_music)
            return FileResponse(first_music.poster.open(), content_type='image/jpeg')
        except:
            raise Http404("poster no found")   
        
        
##? this view is to provide the app of the categori(tab) that contain related music so that the tab 
##? will make decition on which tab is to be show so that no tab with empty music will be displying

class for_Tab_decition_Making(views.APIView) :
    tab_result = {}
    qs = Categoris.objects.all()
    def get(self, request, **kwargs):
        result_energy = self.qs.filter(genres='energy')
        result_relax = self.qs.filter(genres='relax')
        result_sad = self.qs.filter(genres='sad')
        result_sleep = self.qs.filter(genres='sleep')
        result_romance = self.qs.filter(genres='romance')
        result_worship = self.qs.filter(genres='worship')
        result_workout = self.qs.filter(genres='workout')
        result_meditations = self.qs.filter(genres='meditations')
        result_padcast = self.qs.filter(genres='podcast')
        result1 = self.qs.filter(genres='book')
        
        if result1:
            related_book = Categoris.objects.get(genres = 'book')
            audio_book = related_book.music.all().exists()
            self.tab_result['audio_book_exists'] = audio_book
        else :
            self.tab_result['audio_book_exists'] = False
        
        if result_energy:
            outPut = Categoris.objects.get(genres = 'energy')
            related = outPut.music.all().exists()
            self.tab_result['energy_exists'] = related
        else :
            self.tab_result['energy_exists'] = False
        
        
        if result_relax:
            outPut = Categoris.objects.get(genres = 'relax')
            related = outPut.music.all().exists()
            self.tab_result['relax_exists'] = related
        else :
            self.tab_result['relax_exists'] = False
            
        if result_sad:
            outPut = Categoris.objects.get(genres = 'sad')
            related = outPut.music.all().exists()
            self.tab_result['sad_exists'] = related
        else :
            self.tab_result['sad_exists'] = False
        
        if result_sleep:
            outPut = Categoris.objects.get(genres = 'sleep')
            related = outPut.music.all().exists()
            self.tab_result['sleep_exists'] = related
        else :
            self.tab_result['sleep_exists'] = False
            
        if result_romance:
            outPut = Categoris.objects.get(genres = 'romance')
            related = outPut.music.all().exists()
            self.tab_result['romance_exists'] = related
        else :
            self.tab_result['romance_exists'] = False
        
        
        if result_worship:
            outPut = Categoris.objects.get(genres = 'worship')
            related = outPut.music.all().exists()
            self.tab_result['worship_exists'] = related
        else :
            self.tab_result['worship_exists'] = False
            
        
        if result_workout:
            outPut = Categoris.objects.get(genres = 'workout')
            related = outPut.music.all().exists()
            self.tab_result['workout_exists'] = related
        else :
            self.tab_result['workout_exists'] = False
            
        if result_meditations:
            outPut = Categoris.objects.get(genres = 'meditations')
            related = outPut.music.all().exists()
            self.tab_result['meditations_exists'] = related
        else :
            self.tab_result['meditations_exists'] = False
           
           
        if result_padcast:
            outPut = Categoris.objects.get(genres = 'padcast')
            related = outPut.music.all().exists()
            self.tab_result['padcast_exists'] = related
        else :
            self.tab_result['padcast_exists'] = False
        
        return Response(self.tab_result)

#!?###############################################################################################3
                               # this viwes is for the app tabs                                     
                               ################################?

##########################################################
#TODO  this section of code contain all the home_tab page view of the app 
#########################################################
import random
#todo ;; this ramdomly select collection for each request 
class Home_Collection_Quick_Pick(generics.ListAPIView):
    serializer_class = Collections_Serializer_
    queryset = Collections.objects.all()
    lookup_field = 'pk'
    count_value = 12
    
    def get_queryset(self):
        total_count = Collections.objects.count()
        max_offset = max(0, total_count - self.count_value)
        random_offset = random.randint(0, max_offset)
        # return super().get_queryset()
        print('......', random_offset, max_offset)
        return Collections.objects.all()[random_offset:random_offset+self.count_value]
    


class Home_Album_Quick_Pick(generics.ListAPIView):
    serializer_class = Album_Serializer_
    queryset = Album.objects.all()
    lookup_field = 'pk'
    count_value = 5
    
    def get_queryset(self):
        total_count = Album.objects.count()
        max_offset = max(0, total_count - self.count_value)
        random_offset = random.randint(0, max_offset)
        # return super().get_queryset()
        print('......', random_offset, max_offset)
        return super().get_queryset()[random_offset:random_offset+self.count_value]
    
class AlbumPosterRender(views.APIView):
    def get(self, request, pk):
        try:
            instance = Album.objects.get(pk=pk)
            first_music = instance.music.all().first()
            
            print('.....................;', first_music)
            return FileResponse(first_music.poster.open(), content_type='image/jpeg')
        
        except:
            raise Http404("poster no found")          
        
##########################################################3
#TODO         this view is for the app energy_tab view
#########################################################3        
class For_Energy_Tabs(generics.ListAPIView):
    serializer_class = Collections_Serializer_
    queryset = Collections.objects.all()
    lookup_field = 'pk'
    count_value = 11
    
    def get_queryset(self):
        print(related_collections := Categoris.objects.get(genres='energy').collection.all())
        total_count = related_collections.count()
        
        # total_count = Collections.objects.count()
        max_offset = max(0, total_count - self.count_value)
        print(max_offset,total_count, self.count_value)
        random_offset = random.randint(0, max_offset)
        
        return related_collections[random_offset:random_offset+self.count_value]
    
    


##########################################################3
#TODO         this view is for the app sad_tab view
#########################################################3        
class For_Sad_Tabs(generics.ListAPIView):
    serializer_class = Collections_Serializer_
    queryset = Collections.objects.all()
    lookup_field = 'pk'
    count_value = 11
    
    def get_queryset(self):
        print(related_collections := get_object_or_404(Categoris, genres='sad').collection.all())
        total_count = related_collections.count()
        
        # total_count = Collections.objects.count()
        max_offset = max(0, total_count - self.count_value)
        print(max_offset,total_count, self.count_value)
        random_offset = random.randint(0, max_offset)
        
        return related_collections[random_offset:random_offset+self.count_value]
    

##########################################################3
#TODO         this view is for the app Relax_Tabs view
#########################################################3        
class For_Relax_Tabs(generics.ListAPIView):
    serializer_class = Collections_Serializer_
    queryset = Collections.objects.all()
    lookup_field = 'pk'
    count_value = 11
    
    def get_queryset(self):
        print(related_collections := get_object_or_404(Categoris, genres='relax').collection.all())
        total_count = related_collections.count()
        
        # total_count = Collections.objects.count()
        max_offset = max(0, total_count - self.count_value)
        print(max_offset,total_count, self.count_value)
        random_offset = random.randint(0, max_offset)
        
        return related_collections[random_offset:random_offset+self.count_value]  
    

##########################################################3
#TODO         this view is for the app sleep_Tabs view
#########################################################3        
class For_Sleep_Tabs(generics.ListAPIView):
    serializer_class = Collections_Serializer_
    queryset = Collections.objects.all()
    lookup_field = 'pk'
    count_value = 11
    
    def get_queryset(self):
        related_collections = get_object_or_404(Categoris, genres='sleep').collection.all()
        print('relatede collections are', related_collections)
        total_count = related_collections.count()
        
        # total_count = Collections.objects.count()
        max_offset = max(0, total_count - self.count_value)
        print(max_offset,total_count, self.count_value)
        random_offset = random.randint(0, max_offset)
        
        return related_collections[random_offset:random_offset+self.count_value]  


##########################################################3
#TODO         this view is for the app romance Tabs view
#########################################################3        
class For_Romance_Tabs(generics.ListAPIView):
    serializer_class = Collections_Serializer_
    queryset = Collections.objects.all()
    lookup_field = 'pk'
    count_value = 11
    
    def get_queryset(self):
        related_collections = get_object_or_404(Categoris, genres='romance').collection.all()
        total_count = related_collections.count()
        
        # total_count = Collections.objects.count()
        max_offset = max(0, total_count - self.count_value)
        print(max_offset,total_count, self.count_value)
        random_offset = random.randint(0, max_offset)
        
        return related_collections[random_offset:random_offset+self.count_value] 
    

##########################################################3
#TODO         this view is for the app worship Tabs view
#########################################################3        
class For_Worship_Tabs(generics.ListAPIView):
    serializer_class = Collections_Serializer_
    queryset = Collections.objects.all()
    lookup_field = 'pk'
    count_value = 11
    
    def get_queryset(self):
        related_collections = get_object_or_404(Categoris, genres='worship').collection.all()
        total_count = related_collections.count()
        
        # total_count = Collections.objects.count()
        max_offset = max(0, total_count - self.count_value)
        print(max_offset,total_count, self.count_value)
        random_offset = random.randint(0, max_offset)
        
        return related_collections[random_offset:random_offset+self.count_value] 
    

##########################################################3
#TODO         this view is for the app workout Tabs view
#########################################################3        
class For_Workout_Tabs(generics.ListAPIView):
    serializer_class = Collections_Serializer_
    queryset = Collections.objects.all()
    lookup_field = 'pk'
    count_value = 11
    
    def get_queryset(self):
        related_collections = get_object_or_404(Categoris, genres='workout').collection.all()
        total_count = related_collections.count()
        
        # total_count = Collections.objects.count()
        max_offset = max(0, total_count - self.count_value)
        print(max_offset,total_count, self.count_value)
        random_offset = random.randint(0, max_offset)
        
        return related_collections[random_offset:random_offset+self.count_value] 
    
    

##########################################################3
#TODO         this view is for the app meditation Tabs view
#########################################################3        
class For_Meditation_Tabs(generics.ListAPIView):
    serializer_class = Collections_Serializer_
    queryset = Collections.objects.all()
    lookup_field = 'pk'
    count_value = 11
    
    def get_queryset(self):
        related_collections = get_object_or_404(Categoris, genres='meditation').collection.all()
        total_count = related_collections.count()
        
        # total_count = Collections.objects.count()
        max_offset = max(0, total_count - self.count_value)
        print(max_offset,total_count, self.count_value)
        random_offset = random.randint(0, max_offset)
        
        return related_collections[random_offset:random_offset+self.count_value] 



##########################################################3
#TODO         this view is for the app podcast Tabs view
#########################################################3        
class For_Podcast_Tabs(generics.ListAPIView):
    serializer_class = Collections_Serializer_
    queryset = Collections.objects.all()
    lookup_field = 'pk'
    count_value = 11
    
    def get_queryset(self):
        related_collections = get_object_or_404(Categoris, genres='podcast').collection.all()
        total_count = related_collections.count()
        
        # total_count = Collections.objects.count()
        max_offset = max(0, total_count - self.count_value)
        print(max_offset,total_count, self.count_value)
        random_offset = random.randint(0, max_offset)
        
        return related_collections[random_offset:random_offset+self.count_value] 
    


##########################################################3
#TODO         this view is for the app audio book Tabs view
#########################################################3        
class For_book_Tabs(generics.ListAPIView):
    serializer_class = Collections_Serializer_
    queryset = Collections.objects.all()
    lookup_field = 'pk'
    count_value = 11
    
    def get_queryset(self):
        related_collections = get_object_or_404(Categoris, genres='book').collection.all()
        total_count = related_collections.count()
        
        # total_count = Collections.objects.count()
        max_offset = max(0, total_count - self.count_value)
        print(max_offset,total_count, self.count_value)
        random_offset = random.randint(0, max_offset)
        
        return related_collections[random_offset:random_offset+self.count_value] 

##########################################################################3=
##TODO  this views will be for the rest of the tap's######################
#########################################################################


# class For_Relax_Tabs(generics.GenericAPIView):
#     pass

# class For_Sad_Tabs(generics.GenericAPIView):
#     pass

# class For_Sleep_Tabs(generics.GenericAPIView):
#     pass

# class For_Romance_Tabs(generics.GenericAPIView):
#     pass

# class For_Worship_Tabs(generics.GenericAPIView):
#     pass

# class For_Workout_Tabs(generics.GenericAPIView):
#     pass

# class For_Meditation_Tabs(generics.GenericAPIView):
#     pass

# class For_Podcast_Tabs(generics.GenericAPIView):
#     pass

import json

###TODO VIEW FOR FIILE UPLOADING #######################
class Upload_Collection(generics.CreateAPIView):
    serializer_class =  Collections_Serializer_
    queryset = Collections.objects.all()
    # lookup_field = 'pk'
    
    def perform_create(self, serializer):
        categoris =self.request.data.get('categoris')
        print('the categori name ',categoris)
        catego = get_object_or_404(Categoris, genres = categoris)
        # serializer_ = self.get_serializer(data = self.request.data)
        # serializer.is_valid(raise_exception=True)
        if(catego):
            #! the variable serializer is coming from the create methode from the mixine CreateModelMixin:
            serializer.save(categoris = catego)
    

class Upload_Album(generics.CreateAPIView):
    serializer_class = Album_Serializer_
    queryset = Album.objects.all()
    lookup_field = 'pk'
    
    

class Upload_Music(generics.CreateAPIView):
    serializer_class = Music_Serializer_
    queryset = Music.objects.all()
    lookup_field = 'pk'
    def perform_create(self, serializer):
    #todo  for collection check
        collection_name = self.request.data.get('collections')
        album_name = self.request.data.get('album')
        categoris_ =self.request.data.get('categoris')
        catego = get_object_or_404(Categoris, genres = categoris_)
        
        if collection_name:
            print(collection_name)
            result = Collections.objects.all().filter(name=collection_name)
            if(result):
                collection_obj = get_object_or_404(Collections, name = collection_name)
            else:
                collection_obj = None    
            
            # print(f'......{result}........')
            # if(collection_obj):
            serializer.save(categoris=catego, collections=[collection_obj]   )
            print('saving............')
            # return super().perform_create(serializer, )
        elif(album_name):
            result = Album.objects.all().filter(name=album_name)
            # # print('👊👊👊👊👊👊👊👊👊👊👊👊')
            if(result):
                album_obj = get_object_or_404(Album, name = album_name)
            else:
                album_obj =None
            serializer.save(categoris=catego, album=album_obj)
            print('saving............')
        # Music_Serializer_.errors
    
    


from rest_framework.parsers import MultiPartParser, FormParser

class Upload_Music_File(views.APIView):
    parser_classes = (MultiPartParser, FormParser)##! document this important

    def post(self, request, *args, **kwargs):
        print('am here.............................')
        music_name = request.data.get('music_name')
        file = request.data.get('file')
        print(file)
        print(music_name)
        if not music_name or not file:
            return Response({'error': 'music_name and file are required.'}, status=400)
        try:
            music = Music.objects.get(name=music_name)
        except Music.DoesNotExist:
            return Response({'error': 'Music not found.'}, status=404)
        serializer = Music_File_Serializer_(data={'file': file, 'music': music.id})
        # print(serializer.data)
        if serializer.is_valid():
            print(music,',,,,,,,')
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)






# class Upload_Music(views.APIView):
    
#     def post(self, request, **kwargs):
#         # global collection_obj 
#         collection_name = request.data.get('collections')
#         result = Collections.objects.all().filter(name=collection_name)
#         print(result.exists())
#         if(result.exists()):
#             collection_obj = Collections.objects.get(name=collection_name)
#             print('lllllllllllllllll')
#         else:
#             collection_obj = None
        
#         categorie = request.data.get('categoris')
#         Catgo = get_object_or_404(Categoris, genres=categorie)    
        
#         serializer_music = Music_Serializer_(data=request.data, context={'request': request})
            
#         if serializer_music.is_valid():
#             print(collection_name)
#             if collection_name == None:
#                 # print('11111111111')
#                 serializer_music.save(categoris = Catgo,)
#                 return Response(serializer_music.data)
#             else:
#                 print('22222222222')
#                 print(collection_obj)
#                 serializer_music.save(categoris = Catgo, collections=collection_obj)
#                 return Response(serializer_music.data)
#         else:
#             raise Http404("not save")     
        




##todo ######################



# class Upload_Music_File(views.APIView):
#     pass


class Upload_AndCreate_Collection_Music(views.APIView):
    def post(self, request, **kwargs, ):
        send = request.data
        print(send)
        
        
        return Response({'this is the data':"send"})
    
class Upload_AndCreate_Album(generics.GenericAPIView):
    pass



class album_next_Play():
    '''
    this view will handle the next music to play from the album music collection
    no yet implimented
    '''
    pass


'''
##?view for listing music
##?view for listing album
##?view for going to album
##?view for playing songs
##?view for searching songs
##?view for listing artist **
##! in furture
view for uploading songs
view for adding playlists
view for adding downloading songs
view for listing all album related to an artist
view for listing all song related to an artist

'''        

class PosterRender(views.APIView):
    def get(self, request, pk):
        try:
            instance = Music.objects.get(pk=pk)
            return FileResponse(instance.poster.open(), content_type='image/jpeg')
        except Music.DoesNotExist:
            raise Http404("poster no found")
   


import mimetypes  
##todo >> view for handling music playing 
class PlayMusic(generics.GenericAPIView):
    lookup_field = 'pk'
    serializer_class = Music_Serializer_
    queryset = Music.objects.all()
    
    def get(self, request, *args, **kwars):
        # qs = self.get_queryset().filter(music_id=self.kwargs['pk'])
        # music_file_obj_file = list(qs)[0].file
        ######
        music_obj = get_object_or_404(super().get_queryset(), id=self.kwargs['pk'])## ! this is how self.get_object() work
        
        print(f"this is the best way to go {music_obj.music_file}")
        music_file_obj_file = music_obj.music_file.file
        
        ######
        print(music_file_obj_file)
        mime_type, _ = mimetypes.guess_type(music_file_obj_file.name)
        print('this is the type',mime_type)
        file_size = music_file_obj_file.size
        
        response = FileResponse(music_file_obj_file.open(), content_type=mime_type or "application/octet-stream")
        #print(dir(response))
        response['Content-Length'] = str(file_size)
        response['Accept-Ranges'] = 'bytes'
        return response
    