## Buidling Kubeflow Pipelines
-  Here we will be creating our Kubeflow Pipelines and our Kubeflow Dashboard is already running on localhost 8080.
- In the kubeflow dashboard u have various options like: Pipelines, Runs, Recurring Runs, Artifacts, Executions
- First of all we have to create our docker file, then we have to create our training pipeline.
- First we will create our docker file in root directory create a "Dockerfile"
- Once u have created ur dockerfile basically now u will build ur app from this docker file then u will run it and basically u will push ur this docker image to ur docker hub basically for repository management and all, bcoz docker images can be managed only inside a docker environment and docker hub provides u a docker environment for storing images.
- First we will build open any terminal like command prompt terminal, make ensure ur docker desktop is still running in the background and then u will just write in ur vs code terminal: docker build -t my-mlops-app .    ----> Then run it.
- Here "my-mlops-app" is the image name, we can give any image name, after "my-mlops-app" we have space and then fullstop
- It will build ur docker image.
- Now we have build this image for our project now we have to run it: docker run my-mlops-app  ---> Here "my-mlops-app" is the image name that we have build.
- Now open ur docker desktop u will see one name there(name of the docker container i.e. running for the dockerfile that u have created) docker will randomly give the name to the container, but the image name will be "my-mlops-app".
- And it is also running it on localhost:5000 port, the url will come in ur terminal once u execute the command, it is running on 5000 port as u have specified in the dockerfile
- At localhost port 5000 ur app will be running.

- Main Concern: We have to push this image to the docker hub, we have to push this image to the image registry, it ok if it isnot running on local.
- First of all we will write in terminal of ur code: docker login
- Go to ur browser and open docker hub. Log in and make ur account.
- Then again come back to ur VS code then first of all u will tag ur image i.e. "my-mlops-app"
- So u will write the command: docker tag my-mlops-app amritanshu437/my-mlops-app:latest  ---> With the help of this u have renamed u my-mlops-app image name as this ----> amritanshu437/my-mlops-app:latest (Basically renaming) later we are pushing this renamed image.
- Here "amritanshu437" is ur docker hub account username, and then we have the image name i.e. "my-mlops-app", for this we want the latest image.
- The above command will basically tag ur image then u have to push ur image, u have to push ur tagged image.
- Command: docker push amritanshu437/my-mlops-app:latest   ----> Now u are pushing the renamed image  ----> It will start pushing the image from ur local to ur dockerhub
- Note: If the image with same name is already created remove or delete it.
- Go to ur dockerhub(on browser or docker desktop) u will find "my-mlops-app" click on it u will get u image with the name "latest"
- OS of the image will be linux, basically docker run on the linux based images.

- Inside the kubeflow_pipeline directory u will create a file named "mlops_pipeline.py"
- Basically in this file u will write all ur code for ur kubeflow.