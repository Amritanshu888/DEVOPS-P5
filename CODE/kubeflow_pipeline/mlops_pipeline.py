import kfp ## This is basically ur Kubeflow Pipelines it will be used to create ur Kubeflow pipelines
from kfp import dsl ## The full-form of dsl is "domain specific language". What dsl does ?? ---> It basically help us to define our pipeline components.
## What are pipeline components ??
## Basically the steps in a pipeline. How many steps we have in this project ?? ----> If u see ur src folder basically u have only two steps: one is data processing and the other is model training. So u have only two pipeline components ---> So these are known as ur pipeline components

## These below two are the components of ur pipeline
## First of all we will create our first pipeline step i.e. data processing
def data_processing_op():
    return dsl.ContainerOp(
        name="Data Processing",
        image = "amritanshu437/my-mlops-app:latest",## Then we will pass the image on which image u want to apply this data processing operation
        command = ["python", "src/data_processing.py"] ## Basically here u have to pass how u can run this data_processing.py, suppose u are in ur local terminal i.e. ur cmd how u will run this data_processing.py
    ) ## U will return it using dsl container
## In this way u have made ur data_processing component for ur pipeline
## What is the ContainerOp ---> It is a containerized operation, What is Containerized Operation ?? ----> Basically u have ur image i.e. my-mlops-app is ur image and images are run inside a container, so that's why we want to run a container operation

def model_training_op():
    return dsl.ContainerOp(
        name="Model Training",
        image = "amritanshu437/my-mlops-app:latest", ## Image will be same as previous component, model_training component we want to do with the same image only as in data_processing
        command = ["python", "src/model_training.py"]
    )

## So now we have made the components for ur pipeline

### Pipeline starts here...
## Now u have to merge these two components to form a pipeline -----> Basically pipeline is a group of components that are merged together
## To merge we have to use the static method of the dsl..
@dsl.pipeline(
    name="MLOPS Pipeline", ## Here we will pass the name of the pipeline ----> We can name it anything of ur choice.
    description="This is my first ever kubeflow pipeline" ## We can also give the description of ur pipeline ---> Any description of ur choice
)
## Now whatever u write below this static method of urs it will be called ur dsl pipeline
def mlops_pipeline():
    ## Now we have to create our pipeline step so our first step will be data_processing
    data_processing = data_processing_op() ## It is equal to the above component which u created for data processing
    model_training = model_training_op().after(data_processing)  ## Above component for model training which is after data processing
    ## First step is data_processing and then our second step is model_training
    ## How our kubeflow pipeline will understand which step to execute first, whether to execute data_processing or whether to execute model_training
    ## If u have 5 to 6 steps then it will be more confusing for the pipeline, so for this we have write .after() it means as soon as u run data_processing, after data_processing u have to run model_training, not before that after data_processing
    ## For 5 to 6 components also we can write .after(), so first we will write data_ingestion, for data_processing u will write .after(data_ingestion) and same way it goes on for further stages
    ## It will form a chain, it will basically give a rule to ur model training to only get executed after data_processing is completed

## We have defined our pipeline above now we will run our pipeline
### RUN..
if __name__=="__main__":
    ## What we will do is as soon as someone runs this mlops_pipeline.py like this: python kubeflow_pipeline/mlops_pipeline.py
    ## it will generate a yaml file which will have basically all the step compiled and we will upload that yaml file to our kubeflow dashboard
    ## i.e. running on the 8080 port, we will upload that yaml file there as soon as we upload it there and run the pipeline all the steps will get executed
    kfp.compiler.Compiler().compile(
        ## U have to compile ur "mlops_pipeline" which u have created above, we have to compile it in a yaml file and we want that yaml file in the root directory itself
        mlops_pipeline , "mlops_pipeline.yaml"
    )

## It will compile ur whole mlops_pipeline.py and convert it into a yaml file
## Open ur terminal: python kubeflow_pipeline/mlops_pipeline.py  ----> We have to run this whole file
## After u run this in the root directory u will see ur "mlops_pipeline.yaml" file created ----> generated via "mlops_pipeline.py" file.

## Go to ur administrator powershell which will still be handling connection at 8080 port.
## It means our kubeflow pipeline ui is working fine.  ----> Available at 8080 port
## Go to ur localhost 8080 port, refresh it then on the left pane we have a "Pipelines" section go there, on the above u will have a option "+ Upload Pipeline"
## Click on it, then on next page under "New Pipeline" we have two options under "Upload pipeline or pipeline version", in those two we will select "Create a new pipeline"
## Then we will give the pipeline name lets give it "MLOPS", then we will enter Pipeline Description we can give any let's say we gave "hello".
## Then we will select "Upload file", so we will choose the file and we will upload the yaml file i.e. "mlops_pipeline.yaml" file that we just created. The file will be there in the root directory of the project.
## Once uploaded we will click on "Create". ---> This will create ur pipeline. U will see that now u have two steps i.e. data_processing and model_training basically u have made ur two components right.

## The pipeline that u have created will appear in the graphical format on the screen.
## How to run the pipeline ??
## On the top u will have a option of "+ Create Run", just click on it, then Run details page will come where by-default a lot of options will be filled go with those options only, Run Name field also by-default will be filled u can change the run name u can give it any name like "RUN 1"
## U can give it description and also u can list all ur runs inside a particular experiment, in experiment section u can choose that also i.e. under which experiment u want the runs to be listed. And if u want to create a experiment u can create that also from the left pane where u have the experiment tab, u also have the pipelines tab on the left pane where u will get ur "MLOPS" pipeline ----> this is the name that we gave to the pipeline that we created previously.
## Click on "Experiments" in the left pane then on the top we have "+ Create Experiment" click on it, then in details give the experiment name anything like "MLOPS-5", and then give the description u can enter anything. Click on next
## Then go to ur Run for the "MLOPS" pipeline that we created above in the experiment choose the experiment which u created just now i.e. "MLOPS-5", and list that run inside this "MLOPS-5" and then click "Use this Experiment".
## So by this basically u can categorize ur Runs inside a particular experiment
## Run type select as "One-off", service account for kubernetes no need to select bcoz we are running on the local only.
## One-off run type ----> It will run only one time and Recurring run type ----> if u want to execute suppose a pipeline on the daily basis so u will go with the recurring.
## Since we are testing we will go with the One-off
## Finally click on "Start"

## "Run 1" will be listed inside our Experiments under "MLOPS-5" experiment, open this 'Run 1' and our data processing step/component will be inside, clock sign will be there it means that it has started and is in a pending state.
## Double click on this "data processing" step/component and then go in the Logs and here u will see the logs basically right now in this component it is initializing ur pods, u have 5 pods with ur minikube kubernetes u have 5 pods. So it is initializing them
## First time initialization will take 3 to 4 minutes. When u double click on data processing on the top u will have various options like "Close Run", "Terminate Run", "Archive" u have various options.
## In RUN 1 u will have Graph, Run Output, Config.
## On the left pane u also have artifacts basically u can also store artifacts during ur runs.
## Modify ur "mlops_pipeline.py" code a little bit and u can also store ur artifacts like ur model. U can also store model after ur each pipeline.
## In few minutes our pipeline will be executed successfully.
## There we will also have things like: Input/Output, Visualizations(create visualization manually), Details, Volumes, Logs, Pod, Events, ML Metadata.
## U can check any of these.

## Please watch introduction video for this project.