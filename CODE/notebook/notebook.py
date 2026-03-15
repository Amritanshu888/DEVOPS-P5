#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# In[2]:


df = pd.read_csv("../artifacts/raw/data.csv")


# In[3]:


df.head()


# In[4]:


df.columns


# In[26]:


df["Survival_Prediction"].value_counts()


# In[28]:


df.isnull().sum()


# In[29]:


df.duplicated().sum()


# In[30]:


df.shape


# In[31]:


df.info()


# In[32]:


df.describe()


# In[33]:


df.columns


# ### VISUALIZATIONS
# 

# In[35]:


plt.figure(figsize=(5,5))
sns.countplot(x="Cancer_Stage" , hue="Survival_5_years" , data=df , palette="coolwarm")
plt.title("Cancer Stage VS Survival 5 Years")
plt.show()


# In[36]:


plt.figure(figsize=(5,5))
sns.countplot(x="Smoking_History" , hue="Mortality" , data=df , palette="coolwarm")
plt.title("Smoking History VS Mortality")
plt.show()


# In[37]:


plt.figure(figsize=(5,5))
sns.boxplot(x="Cancer_Stage" , y="Tumor_Size_mm" , data=df ,palette="coolwarm" )
plt.title("Tumor Size VS Cancer Stage")
plt.show()


# In[39]:


plt.figure(figsize=(5,5))
sns.boxplot(x="Survival_Prediction" , y="Healthcare_Costs" , data=df ,palette="coolwarm" )
plt.title("Survival Pred VS HeathCare Costs")
plt.show()


# In[40]:


plt.figure(figsize=(5,5))
sns.countplot(x="Cancer_Stage" , hue="Survival_Prediction" , data=df , palette="coolwarm")
plt.title("Cancer Stage VS Survival Prediction")
plt.show()


# ### DATA PROCESSING

# In[41]:


df = df.drop(columns=['Patient_ID'])


# In[43]:


X = df.drop(columns=['Survival_Prediction'])
Y = df["Survival_Prediction"]


# In[49]:


from sklearn.preprocessing import LabelEncoder


# In[50]:


categorical_cols = X.select_dtypes(include=['object']).columns
label_encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    X[col] = le.fit_transform(X[col])
    label_encoders[col] = le


# In[54]:


from sklearn.model_selection import train_test_split


# In[55]:


X_train , X_test , y_train , y_test = train_test_split(X,Y , test_size=0.2 , random_state=42)


# In[58]:


from sklearn.feature_selection import chi2,SelectKBest


# In[59]:


### CHI-SQUARe-TEST

X_cat = X_train.select_dtypes(include=['int64' , 'float64'])
chi2_selector = SelectKBest(score_func=chi2 , k="all")
chi2_selector.fit(X_cat,y_train)


# In[60]:


chi2_scores = pd.DataFrame({
    'Feature' : X_cat.columns,
    "Chi2 Score" : chi2_selector.scores_
}).sort_values(by='Chi2 Score' , ascending=False)


# In[61]:


chi2_scores


# In[62]:


top_features = chi2_scores.head(5)["Feature"].tolist()


# In[64]:


X = X[top_features]


# In[65]:


X.shape


# In[68]:


X_train , X_test , y_train , y_test = train_test_split(X,Y , test_size=0.2 , random_state=42 , stratify=Y)


# ### MODEL BUILDING

# In[70]:


from sklearn.preprocessing import StandardScaler


# In[71]:


scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)


# In[72]:


from sklearn.ensemble import GradientBoostingClassifier


# In[73]:


gb = GradientBoostingClassifier(n_estimators=100 , learning_rate=0.1 , max_depth=3 , random_state=42)


# In[74]:


gb.fit(X_train,y_train)


# In[75]:


y_pred = gb.predict(X_test)


# In[79]:


from sklearn.metrics import accuracy_score , roc_auc_score, classification_report


# In[77]:


accuracy = accuracy_score(y_test , y_pred)


# In[78]:


accuracy


# In[80]:


report = classification_report(y_test,y_pred)


# In[82]:


print(report)


# In[ ]:





# In[86]:


y_proba = gb.predict_proba(X_test)[ : , 1] if len(Y.unique())== 2 else None


# In[87]:


roc_auc_score(y_test , y_proba)


# In[88]:


plt.figure(figsize=(5,5))
plt.barh(top_features , gb.feature_importances_ , color="skyblue")
plt.gca().invert_yaxis()
plt.show()


# ## TESTING

# In[96]:


X.columns


# In[94]:


test_array = np.array([0,0,0,0,0]).reshape(1,-1)


# In[95]:


gb.predict(test_array)


# In[ ]:


#### Scaler...
###  Model ...

