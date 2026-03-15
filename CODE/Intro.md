## Kubeflow and Minikube Installation and Setup
- We are basically doing local setup of Kubeflow Piplines.
- For that first of all u need docker desktop
- Open ur browser and search for docker desktop install, click on the first link and install docker desktop from here.
- Install docker desktop for windows
- Make ensure ur docker desktop is running on the background all the times.
- Initailly we will have no containers, volumes and images.

- We have two types of Kubernetes which u can use on local pc
- Basically one is docker kubernetes, 2nd is minikube ----> We will be using minikube basically, so we have to make ensure that docker desktop kubernetes is not running.
- In the below tab of ur docker desktop u can see that engine running, if u also see a option here kubernetes running then u have to switch of ur kubernetes running bcoz it might cause errors with ur minikube kubernetes.
- In docker on the top nav bar we have settings go to the settings and then there we have "Kubernetes" option click on it, then there is a option of 'Enable Kubernetes' make sure that it is turned off. ---> By default its off only if u have just downloaded the docker desktop.

- Coming to the setup part first of all we have to install the minikube, and since u are not using the docker kubernetes u will be using minikube.
- Go to chrome and search for "minikube install for windows", install minikube for windows. Use .exe download for windows, .exe is easy to setup. This .exe is very easy and beginner friendly to setup.
- Now u have to open that .exe file and go through all the installation procedures by clicking on next next install. After all the things are installed now what u will do basically u will open ur powershell, in ur windows search for powershell ---> u will get ur windows powershell right click on it and choose as "Run as Administrator" and give the permission yes. 
- Then we will give the command: minikube version ---> then press enter ---> this tells minikube has been installed successfully on ur PC.

- Why we choose .exe downloads step why not Windows Package Manager ??
- Bcoz in other steps we need to define the environment variables, after u have installed extracted the zip file u have to set the environment variables, path variables which is hectic, very hectic so we are going with the easy method i.e. our .exe download
- Now we will start ur minikube
- U can check the documentation section also it will be after downloads section in minikube installation.
- Start your Cluster: minikube start ---> this is the command ----> it will be using ur docker driver(make ensure docker desktop is installed and is running in the background), it is pulling the image and it will basically create a kubernetes on ur local pc with around 4000 mb of storage and 4 gb of RAM.
- It will be installing, pulling ur image and then running ur container.  ---> It will install ur minikube
- Basically it creates a docker container with 2 CPU and 4000 MB of memory, so it is pulling some images, then it is generating some certificate and keys, configuring some roles and all, and getting some images from ur gcr, docker.io and all and enabling some add ons that are required.
- We can check also using the commands: minikube status  ----> Here u will get --> type: Control Plane, host: Running, kubelet: Running, apiserver: Running, kubeconfig: Configured.
- If u want to double check just open ur docker, in the container section u will see a container named "minikube" here and it is consuming 39.45% of CPU, and under ports it is running on 5 ports. Basically kubernetes runs on various ports so ur ports will be listed here under Port(s). U will also have container id, images
- First step done we have installed the minikube that will work as our local kubernetes platform, bcoz google has its own kubernetes platform that is ur google kubernetes engine. So now we have our local kubernetes engine i.e. minikube i.e. running on ur docker.

## Next thing to install KubeCTL
- Basically KubeCTL is used to interact with ur Kubernetes, open ur browser and search for "Install KubeCTL" and u will get the first site i.e. Kubernetes official site, just click on it and then in the left pane then u will see under install tools we have a option of "Install and Set Up kubectl on Windows", we will go with the windows, basically there are two types of method these are: 1.Install kubectl binary on Windows(via direct download or curl) 2.Install on Windows using Chocolatey, Scoop, or winget
- So here u will have the curl command u can go with the curl commands, but the better commands and the better way is going with the chocolatey.
- Open ur web browser and search for "Install chocolatey on windows" ----> With chocolatey it becomes very easy, click on the first link, u will be at ur chocolatey website, then choose ur installation method, and install chocolatey for windows, once installed chocolatey come back to ur Kubectl web page and follow the commands for choco.
- In command prompt: choco install kubernetes-cli -----> Same in the powershell that u opened in windows(all the installation commands to be written here)
- As soon as u run this command in the powershell admin(basically u have to run ur powershell with the admin only), ----> This will install Kubernetes CLI.
- Kubectl is basically a command line interface for Kubernetes
- Once u have installed using chocolatey to check whether its perfectly installed or not u will write the command: kubectl version

## Now we have to setup ur Kubeflow
- Go to the browser and search for Kubeflow(since we are doing local deployment and not cloud deployment, local deployment process is a little bit hard than cloud deployment, basically cloud deployment all the configurations are already done by the service provider it can be google and all but in local deployment u have to do the configuration urself)
- We will search for "Kubeflow Local Deployment", u will get the first site of the official Kubeflow i.e. Kubeflow local deployment.
- Just scroll and go for installing with Docker-Desktop option now u can run these commands i.e. ur "kubectl cluster-info" just copy this command and in ur powershell run this.
- After u execute it will give a message: Kubernetes control plane is running at https://127.0.0.1:58366
- The above output means that our cluster is perfectly running. What cluster ?? In ur docker desktop u have ur "minikube" cluster which is perfectly running.
- Open ur browser and paste the above url

- Now on the same Kubeflow Webpage we will have the main part here:
## Deploying Kubeflow Pipelines
- The above header will be there on the Kubeflow Webpage
- Refer here: https://www.kubeflow.org/docs/components/pipelines/operator-guides/installation/
- Then under that header we will have commands under the header: 1. To deploy the Kubeflow Pipelines, run the following commands:
- We will have 4 commands:
- export PIPELINE_VERSION=2.15.0  ----> Here export is basically used for Linux and Mac OS, for windows u have to change the export to set, so final command: set PIPELINE_VERSION=2.15.0, for windows u have to set the command to "set'
- kubectl apply -k "github.com/kubeflow/pipelines/manifests/kustomize/cluster-scoped-resources?ref=$PIPELINE_VERSION"
- kubectl wait --for condition=established --timeout=60s crd/applications.app.k8s.io
- kubectl apply -k "github.com/kubeflow/pipelines/manifests/kustomize/env/dev?ref=$PIPELINE_VERSION"
- Note: We have to execute all of these commands in the same windows powershell admin where we have executed the commands previously. 

- Before running the 4th command open ur command prompt where u will write: kubectl get pod -A
- Then u will run the above 4th powershell command
- Then again open ur command prompt and give the same command again: kubectl get pod -A
- Now when u run "kubectl get pod -A"(in command prompt) after running the 4th command(in powershell) u will get some more containers, and many of the containers here are in our Creation Stage i.e. Container Creating Stage and some are running.
- So u have to wait till all are in the running state.
- U can get some containers in crash loop stage also but no need to worry abt it crash loop stage basically means there our various platforms from where images can be pulled, so if one platform fails it shows "Crash Loop Backoff" so it means images can't be pulled from that platform and it will start pulling it from the next platform. Then it will show us the error Crash Loop Backoff but it will soon be in the running state so u don't have to worry abt it.
- Again run "kubectl get pod -A"(this we are running in command prompt and not in powershell) ----> To check the status of the containers. ---> At normal PC computation power it will take in abt 20-30 minutes.
- Again in command prompt execute the command: "kubectl get pod -A" ----> U will see all the commands in running state

- Come back to ur Powershell terminal, go to ur broswer where u have opened this page ---> https://www.kubeflow.org/docs/components/pipelines/operator-guides/installation/
- There under "2. Verify that the Kubeflow Pipelines UI is accessible by port-forwarding" we have another command: kubectl port-forward -n kubeflow svc/ml-pipeline-ui 8080:80
- Basically the above command will make ur pipeline ui run on our 8080 port
- Copy and paste it in the powershell administrator and then press enter
- Open ur browser and here u will write localhost port 8080---> localhost:8080
- So now u are inside ur Kubeflow dashboard, we have get one error: Failed to retrieve list of pipelines. Click details for more info. ---> This error occurs due to installation processes. ----> Issues with some of the packages.
- Keep refreshing and the error will get fixed.
- Note: Don't close ur administrator powershell terminal ----> Till the time this terminal is alive ur Kubeflow dashboard will keep running.
- As soon as u close ur windows powershell terminal the Kubeflow Dashboard will not run, ur dashboard will also collapse
- We will create a dashboard and then we will monitor our kubeflow pipeline here in this dashboard.