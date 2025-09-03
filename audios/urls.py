from django.urls import path

from audios import views 

urlpatterns = [
    path('for_tab/',views.for_Tab_decition_Making.as_view()),
    path('list_categories', views.List_Categories.as_view(), name='list_categories'),
    path('poster<int:pk>/', views.PosterRender.as_view(), name='poster'),
    path('list_collection/', views.List_Collection.as_view(), name='list_collection'),
    path('collection_music<int:pk>/', views.Collection_music.as_view(), name='collection_musics'),
    path('collection_poster<int:pk>/', views.CollectionPosterRender.as_view(), name='collection_poster'),
    path('album_poster<int:pk>/', views.AlbumPosterRender.as_view(), name='album_poster'),
    path('', views.get_music, name='music'),
    path('search/',views.SearchView.as_view(), name='serach'),
    path('categori/',views.Categorie_Music_List.as_view(), name='categori'),
    path('play/<int:pk>/', views.PlayMusic.as_view(), name='playMusic'),
    # path('home/', views.HomePage.as_view(), name='home'),
    path('album_to_music/<int:pk>/', views.From_Album_TO_Music.as_view(), name='album_to_music'),
    path('list_album/', views.List_Album.as_view(), name='list_album'),
    path('list_music/', views.List_Music.as_view(), name='list_muisc'),
    path('home_collection_quick_pick/', views.Home_Collection_Quick_Pick.as_view(), name='home_collection_quick_pick'),
    path('home_album_quick_pick/', views.Home_Album_Quick_Pick.as_view(), name='home_album_quick_pick'),
    path('upload_collection/', views.Upload_AndCreate_Collection_Music.as_view(), name='upload_collection'),
    ###TODO  for performing create
    path('upload_create_collection/', views.Upload_Collection.as_view(), name='upload_create_collection'),
    path('upload_create_album/', views.Upload_Album.as_view(), name='upload_create_album'),
    path('upload_music/', views.Upload_Music.as_view(), ),
    path('upload_music_file/', views.Upload_Music_File.as_view(), ),
    ###TODO  for energy tab and the rest of the tab's
    path('for_energy_tabs/', views.For_Energy_Tabs.as_view(), name=''),
    path('for_relax_tabs/', views.For_Relax_Tabs.as_view(), name=''),
    path('for_romance_tabs/', views.For_Romance_Tabs.as_view(), name=''),
    path('for_book_tabs/', views.For_book_Tabs.as_view(), name=''),
    path('for_meditation_tabs/', views.For_Meditation_Tabs.as_view(), name=''),
    path('for_podcast_tabs/', views.For_Podcast_Tabs.as_view(), name=''),
    path('for_sad_tabs/', views.For_Sad_Tabs.as_view(), name=''),
    path('for_sleep_tabs/', views.For_Sleep_Tabs.as_view(), name=''),
    path('for_workout_tabs/', views.For_Workout_Tabs.as_view(), name=''),
    path('for_worship_tabs/', views.For_Worship_Tabs.as_view(), name=''),
    
    
]
