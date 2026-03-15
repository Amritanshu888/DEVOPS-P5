## First of all we want the python 3.9 base image/slim image
## If the project is simple u can go with the slim image preferably
FROM python:3.9-slim  
## For image extraction
## Then we have to set the work directory ---> we will create one work directory inside docker i.e. app
WORKDIR /app

## Now we have to copy somethings to our app directory
COPY . /app
## What this command will do is that inside app it will copy all the contents of my local directory(all the files/folders in root directory will be inside ur app)
# '.' means all the contents, copying all the contents to ur local directory to ur app directory i.e. ur docker directory.

## For installing all the packages and requirements
RUN pip install --no-cache-dir -e .
## Before writing -e . u will write "no-cache-dir" it means the previous cache will be deleted and the latest cache will remain each time ur docker file is running

## Then we will give the flask port, basically where our flask app is running --> 5000 port
EXPOSE 5000
## Basically flask app by default runs on 5000 port

CMD ["python" , "application.py"]
## i.e. how u run ur file which is "python application.py"


