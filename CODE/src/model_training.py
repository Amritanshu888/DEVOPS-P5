import os
import joblib
import numpy as np
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,roc_auc_score
from src.logger import get_logger
from src.custom_exception import CustomException

import mlflow
import mlflow.sklearn

logger = get_logger(__name__)

class ModelTraining:
    def __init__(self,processed_data_path = "artifacts/processed"):
        self.processed_data_path = processed_data_path
        self.model_dir = "artifacts/models"
        os.makedirs(self.model_dir,exist_ok=True)

        logger.info("Model Training Initialization...")

    def load_data(self):
        try:
            self.X_train = joblib.load(os.path.join(self.processed_data_path , "X_train.pkl"))
            self.X_test = joblib.load(os.path.join(self.processed_data_path , "X_test.pkl"))
            self.y_train = joblib.load(os.path.join(self.processed_data_path , "y_train.pkl"))
            self.y_test = joblib.load(os.path.join(self.processed_data_path , "y_test.pkl"))

            logger.info("Data loaded for Model")
        except Exception as e:
            logger.error(f"Error while loading data for model {e}")
            raise CustomException("Failed to load data for model..")
        
    def  train_model(self):
        try:
            self.model = GradientBoostingClassifier(n_estimators=100 , learning_rate=0.1 , max_depth=3 , random_state=42)
            self.model.fit(self.X_train,self.y_train)

            joblib.dump(self.model , os.path.join(self.model_dir , "model.pkl"))

            logger.info("Model trained and saved sucesfully...")

        except Exception as e:
            logger.error(f"Error while training model {e}")
            raise CustomException("Failed to train model...")
        
    def evaluate_model(self):
        try:
            y_pred = self.model.predict(self.X_test)

            y_proba = self.model.predict_proba(self.X_test)[ : , 1] if len(self.y_test.unique())== 2 else None

            accuracy =  accuracy_score(self.y_test , y_pred)
            precision = precision_score(self.y_test , y_pred , average="weighted")
            recall = recall_score(self.y_test , y_pred,  average="weighted")
            f1 = f1_score(self.y_test , y_pred,  average="weighted")

            mlflow.log_metric("accuracy" , accuracy)
            mlflow.log_metric("Precison" , precision)
            mlflow.log_metric("Recall Score " , recall)
            mlflow.log_metric("F1_score" , f1)

            logger.info(f"Accuracy : {accuracy} ; Precision : {precision} ; Recall : {recall} ; F1-Score : {f1}")

            roc_auc = roc_auc_score(self.y_test , y_proba)
            mlflow.log_metric("ROC-AUC" , roc_auc)


            logger.info(f"ROC-AUC Score : {roc_auc}")

            logger.info("Model evaluation done...")

        except Exception as e:
            logger.error(f"Error while evaluating model {e}")
            raise CustomException("Failed to evaluate model...")
        
    def run(self):
        self.load_data()
        self.train_model()
        self.evaluate_model()

if __name__=="__main__":
    with mlflow.start_run():
        trainer = ModelTraining()
        trainer.run()   

## Execute this code: python src/model_training.py ---> After it will get executed mlruns folder will be created in ur root/present directory
## Then run this command in the terminal: mlflow ui  --> Press enter ---> It will give u a ip address and then just we have to hit on that ip address
## Just hit on it and u will be at ur mlflow ui where u will be able to see ur experiment, click on that experiment then u can see Overview, Model Metrics, System Metrics, Traces and Artifacts
## But these are all things locally but we have to perform on the server or online mode so for that purpose we will be using DagsHub.
## What we did previously is our local mlflow deployment
## Come to ur VS Code again ---> We will be doing with the help of DagsHub so that we can do online experiment tracking.
## Go to ur browser search for DagsHub make ur account u can make either using github or google, once u are logged in signed in u will get a create repo button here.
## Create the new repo click on "Create a blank repository", enter the repository name "TESTING"(we can choose any name), visibility will be public and then finally click on "Create Repository"
## There on next page u also have a option of "Connect Repository" from where u can connect with ur github repo also. So this DagsHub can also be used as a SCM, it can also be used as a another github for ur code
## But we don't require another SCM our main point is Experiments
## First push ur code to the github by using git commands in the terminal, then go to ur dagshub repo which u have just created above named "TESTING", there u will have the option to "Connect ur Repository" click on it.
## Go with the github option by clicking on "Connect" select the repository which u want to connect u will get the option for authorization here make ensure u authorize it, select the repo which u want to connect, select this project repo.
## Now ur project will be connected with ur dagshub, once its connected on the top right u will get a option "Remote", there in remote we have three options: "Code", "Data", "Experiments".
## Go with the experiments one and there u will have a url "MLflow Tracking Remote", copy this url and save it.
## Command: set MLFLOW_TRACKING_URI = The copied url   ---> set can only be used when u are working with windows. If u are working with linux and mac we will go with Export Command
## Next we need our DagsHub username, so u will need ur dagshub account username here.
## Command: set MLFLOW_TRACKING_USERNAME = Ur dagshub username
## Now we need password ----> For password in ur dagshub account go to ur settings and then go to Tokens and then there in Manage Personal Access Token we will have a button "Generate New Token", click on it
## Name the token anything of ur choice like "abcd" ---> This will be our token name, then click on "Generate Token", and copy this token to save it.
## Command: set MLFLOW_TRACKING_PASSWORD = Ur copied token
## These three commands we will be executing in our vs code terminal one by one. ----> This will give u access to ur dagshub ----> The last command that we are executing(the password one)
## Now finally u will run: python src/model_training.py
## After its executed it will tell u to see the experiments at dagshub, by clicking on the link u can view the experiments at dagshub.
## Now this is in the online mode we can see mlflow tracking experiments in the online mode on dagshub.
## Previously it was local mode but now using dagshub its in online mode.
## By clicking on experiments u can see ur metrics that are getting tracked. In mlflow for each experiment we will have: Overview, Model Metrics, System Metrics, Traces, Artifacts
## Click on model metrics u will get ur f1_score, recall score, precision, accuracy and roc-auc
## The only difference is that ur previous mlflow is in local and now it is in online mode.
## U can also go to ur dagshub then go to ur certain repository that u have made refresh it and here u can go in the experiments from the top nav bar ---> here u can also see ur experiments here, there we also have a button "Go to MLflow UI" from where u can go to the mlflow ui to see these experiments.
## There in experiments u will have ur f1_score, precision, roc-auc, recall score, accuracy ---> This u will be able to see in the experiments section in dagshub without going to the mlflow ui.
## Click on "Go to MLflow UI" to get the more detailed and visualized analytics.
## In Artifacts u will find ur saved data, if u have saved it.