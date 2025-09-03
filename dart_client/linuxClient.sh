#!/bin/bash

name='{"neme":"olisa"}'
curl -X POST -H "Content-Type: application/json" -d "{\"user\":$name}" http://127.0.0.1:8000/music/upload_collection/