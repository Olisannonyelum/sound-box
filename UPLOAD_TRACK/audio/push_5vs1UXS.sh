#!/bin/bash





function upload_music_file(){
  API_URL="http://127.0.0.1:8000/music/upload_music_file/"
  AUDIO_FILE="$1"
  MUSIC_NAME="${1%.*}"  # Replace with the actual music name

  curl -X POST "$API_URL" \
    -F "file=@${AUDIO_FILE}" \
    -F "music_name=${MUSIC_NAME}"
}


function create_music(){
  endpoint=http://127.0.0.1:8000/music/upload_music/
  data="{\"name\":\"${1%.*}\", \"categoris\":\"$2\", \"collections\":\"line\"}"
  # data="{"name":"black", "collections":"line", "categoris":"hip"}"

  curl -X POST -H "Content-Type: application/json" -d "$data" $endpoint
  status=$?
  ##! error chacker
  case $? in
    0)
    upload_music_file $1
    ;;
    1)
    echo 'unsupported protecol'
    ;;
    7)
    echo 'failed to connect'
    ;;
    *)
  esac

}


function create_collection () {
  endpoint="http://127.0.0.1:8000/music/upload_create_collection/"

  data="{\"name\":\"$1\", \"categoris\":\"$2\"}"
  echo "file is $1 and the genre is $2"

  curl -X POST -H "Content-Type: application/json" -d "$data" $endpoint

  status=$?
  ##! error chacker
  case $? in
      0)
      echo 'sucsses'
      ##TODO  this will iterate throught the current open file and upload to the url
      for file in *
      do
        if [$file -eq "push*"]
        then
            continue
        fi
        create_music $file $2
      done
      ;;
      1)
      echo 'unsupported protecol'
      ;;
      7)
      echo 'failed to connect'
      ;;
      *)
      echo 'fail'

  esac
}


##! the folder name should be the name of the collection 
folder="$(folder="$(pwd)"&&echo ${folder##*/} )"


select choice in collections album finished
do
  case  $choice in 
      collections)
      select genres in hip workout jazz christian energy relax sleep romance sad
      do 
        echo "you have selected $genres"
        echo "running create collection ....."
        create_collection $folder $genres ##TODO create collection
      done
      break
          ;;
      album) 
          echo "album"
          ;;
      finished) 
          echo "finished"
          break
          ;;
      *)
        echo "unknown"
          ;;
  esac
  
done

















# endpoint="http://127.0.0.1:8000/music/upload_create_collection/"

# data="{\"name\":\"blank\", \"categoris\":\"hip\"}"

# curl -X POST -H "Content-Type: application/json" -d "$data" $endpoint

# endpoint=http://127.0.0.1:8000/music/upload_music/
# data="{\"name\":\"black\", \"categoris\":\"hip\", \"collections\":\"line\"}"
# # data="{"name":"black", "collections":"line", "categoris":"hip"}"

# curl -X POST -H "Content-Type: application/json" -d "$data" $endpoint



# API_URL="http://127.0.0.1:8000/music/upload_music_file/"
# AUDIO_FILE="/home/blank/Music/gospel/sad/Sad boy/4AM [jv6G7K2rlso].mp3"
# MUSIC_NAME="black"  # Replace with the actual music name

# curl -X POST "$API_URL" \
#   -F "file=@${AUDIO_FILE}" \
#   -F "music_name=${MUSIC_NAME}"