from django.db import models
from django.dispatch import receiver 
from django.db.models.signals import pre_save, post_save

 
# Create your models here.
class Categoris(models.Model):
    choice = [
        ('book','AudioBook'),
        ('podcast','Podcast'),
        ('meditations','Meditation'),
        ('workout','Workout'),
        ('worship','Worship'),
        ('romance','Romance'),
        ('sad','Sad'),
        ('sleep','Sleep'),
        ('relax','Relax'),
        ('energy','Energy'),
        ('hip','Hiphop'),
        ('blus','Bluse'),
        ('jazz','Jazz'),
        ('christian', 'Christian'),
        ('letcode', 'Let Code')
    ]
    genres = models.TextField(choices=choice, unique=True)
    
        
    
    def __str__(self):
        return self.genres


class Collections(models.Model):
    name = models.TextField(max_length=50, unique=True)
    categoris = models.ForeignKey(to=Categoris, blank=False, null=False, on_delete=models.CASCADE, related_name='collection')
    

    def __str__(self):
        return self.name
    
class Album(models.Model):
    name = models.TextField(unique= True)
    poster = models.ImageField(upload_to='album_poster/', blank= True, null=True)
    
    def __str__(self):
        return self.name
    
    @property
    def Number_of_related_music(self):
        return self.music.all().count
        
class Music(models.Model):
    name = models.TextField(null=True, blank=True )
    categoris = models.ForeignKey(to=Categoris, blank=False, null=False, on_delete=models.CASCADE, related_name='music')
    album = models.ForeignKey(Album, on_delete=models.CASCADE, null=True, blank=True, related_name='music')
    collections = models.ManyToManyField(Collections, related_name='music', null=True, blank=True,)
    poster = models.ImageField(upload_to='music_poster/', blank=True, null=True)
    
    def __str__(self):
        return self.name
    
    
class Artist(models.Model):
    name = models.CharField(max_length=50, blank=False)
    music = models.ManyToManyField(Music, through='Futured', related_name='artist',)
    album = models.ForeignKey(Album,blank=True, null=True, on_delete=models.CASCADE )
    
    def __str__(self):
        return self.name
    
    
#todo : this is an intermediate class for the relationship of artist and music
class Futured(models.Model):
    artist = models.ForeignKey(Artist, blank=False, on_delete=models.CASCADE)
    # artist_futured = models.ForeignKey(Artist, blank= True, on_delete=models.CASCADE)
    music = models.ForeignKey(Music, blank=False, on_delete=models.CASCADE, related_name='futured')
    upload_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.artist

'''
class ArtistMusic(models.Model):
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    music = models.ForeignKey(Music, on_delete=models.CASCADE, related_name='artist_music')
    upload_date = models.DateTimeField(auto_now_add=True)
    # Optional: if you want to track featured artists
    featured_artist = models.ForeignKey(Artist, blank=True, null=True, on_delete=models.CASCADE, related_name='featured_in')

'''
    
class Music_File(models.Model):
    file = models.FileField(upload_to='audio/')
    music = models.OneToOneField(to=Music, on_delete=models.CASCADE, null=True, blank=True, related_name='music_file')
    
    def __str__(self):
        return str(self.file.name.split('/')[-1])
  
class Poster(models.Model):
    album = models.OneToOneField(to=Album, blank=True, null=True, on_delete=models.CASCADE, related_name='poster_releated')
    # music = models.ManyToManyField(to=Music)
    poster = models.ImageField(upload_to='album_poster/', blank= True, null=True)
    
    
'''
    code to query all the music an artist is include look like this

    artist = Artist.objects.get(name="Artist Name")
    music_list = artist.music.all() #! this line  of code is because the artist is in a 
    ##! many to many relationship and we are not expection just a single music as in one to many
    ##! where we have music = models.foreignkey() then we have something like this
    ##! music_list = artist.music.<any-field-in-the-music>.
    ##! but in a may to many we expect not just one music but a query on releted music

'''

# class olisa(models.Model):
#     name = models.TextField()
    
    # def __str__(self):
    #     return 'blank'
    #     # return super().__str__()
    
from mutagen.mp4 import MP4
from mutagen import File
from django.core.files.base import ContentFile
from django.core.files import File as File_1
import eyed3
@receiver([post_save, pre_save], sender=Music_File)
def signal_receiver_music_file(sender, **kwargs):
    image_bytes = None
    instance = kwargs.get('instance')
    # Ensure the related music exists and file is present
    if instance.music and instance.file:
    ##! i will be adding a logic to add that create a recode on the realation of artist to music base on the extracted info       
        # Extract the file name (without extension)
        file_name = instance.file.name.split('/')[-1].split('.')[0]
        # Set the music name to the file name
        instance.music.name = file_name
        instance.music.save()
        print(f"Music name updated to: {file_name},")
    
        extention = str(instance.file).split('.')[-1]
        print(f'the extentions is {extention}')
        ##! this handle  M4A
        if extention == "m4a":
            print('jjjjjjjjjjjjjjjjjjjjjjjjjjjjjj',extention)
            file_path = instance.file  # Use .path, not .name
            mp4_file = MP4(file_path)
            if 'covr' in mp4_file.tags:
                covers = mp4_file.tags['covr']
                if covers:
                    cover = covers[0]
                    # Check cover format
                    # ext = 'jpg' if cover.imageformat == MP4Cover.FORMAT_JPEG else 'png'
                    instance.music.poster.save(f'{file_name}.jpg', ContentFile(cover), save=True) #this is the way to save file to a model field
                    ##! no need for 'instance.music.save()' because in the above line of code save is set to True
                    # instance.music.save()
                else:
                    print("No cover image found in covr tag.")
            else:
                print("No covr tag found in file.")
                print('using defualt image ....')
                with open('UPLOAD_TRACK/default/One Piece.jpeg', 'rb') as f:
                    instance.music.poster.save('default', File_1(f), save=True)

        ##! this handle  MP4
        elif extention == "mp4":
            print('jjjjjjjjjjjjjjjjjjjjjjjjjjjjjj',extention)
            file_path = instance.file  # Use .path, not .name
            mp4_file = MP4(file_path)
            if 'covr' in mp4_file.tags:
                covers = mp4_file.tags['covr']
                if covers:
                    cover = covers[0]
                    # Check cover format
                    # ext = 'jpg' if cover.imageformat == MP4Cover.FORMAT_JPEG else 'png'
                    instance.music.poster.save(f'{file_name}.jpg', ContentFile(cover), save=True) #this is the way to save file to a model field
                    ##! no need for 'instance.music.save()' because in the above line of code save is set to True
                    # instance.music.save()
                else:
                    print("No cover image found in covr tag.")
            else:
                print("No covr tag found in file.")
                print('using defualt image ....')
                with open('UPLOAD_TRACK/default/One Piece.jpeg', 'rb') as f:
                    instance.music.poster.save('default', File_1(f), save=True)
        
            
        ##! this is for handling MP3   
        elif extention == 'mp3':
            print('yes...............')
            # Save image_bytes to a file or Django ImageField
            # print(instance.file,',,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,')   
            file = File(instance.file)
            if file is None:
                    pass
            # print(dir(file))
            # TODO ******* find a way to extract the artist embeded in this file ********
            if file.tags and hasattr(file, 'tags'):
                print(extention)
                for tag in file.tags.values():
                    if tag.FrameID == 'APIC':
                        image_bytes = tag.data #image bytes
            
                instance.music.poster.save(f'{file_name}.jpg', ContentFile(image_bytes), save=True)      
                instance.music.save()
        else:
            print('using defualt image ....')
            with open('UPLOAD_TRACK/default/One Piece.jpeg', 'rb') as f:
                instance.music.poster.save('default', File_1(f), save=True)
    
    
@receiver([post_save, pre_save], sender=Music)
def signal_receiver(sender, instance, **kwargs):
    instance = kwargs.get('instance')
    # print(dir(instance))
    # print(instance.id,'lllllllllllllllllllllllllllllllllllllllllllllllllll')
    if hasattr(instance, 'music_file'):
        print('yes......................................')
        instance.name = str(instance.music_file.file).split('/')[1].split('.')[0]
        instance.save
        print(instance.music_file)
    else:
        print('no....................................')
        
        
        
#  '''
# from django.core.files import File

# # Example: update with a new image from disk
# with open('/path/to/new_image.jpg', 'rb') as f:
#     music.poster.save('new_image.jpg', File(f), save=True)
#  '''   
    
        
                # print(file)
    # print(file := eyed3.load('/home/blank/Documents/workSpace/soundBox project/UPLOAD_TRACK/audio/ULTIMO_SLOWED_BRAZILIAN_CHIPFUNK_48k.ogg'))
    