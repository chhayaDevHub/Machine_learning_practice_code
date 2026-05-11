#!/usr/bin/env python
# coding: utf-8

# In[16]:


# 1st Misiing Data Handling
import pandas as pd

Data={"Name":['Jhon','Anna','Sam','Dhruv','Jeeny','Chhaya'],"Age":[24,30,None,None,35,25],
      "Salary":[2500,3500,None,5600,None,6000]}

df=pd.DataFrame(Data)
print("Employee Dataset")
print(df)

# first isnull() to find missing values
print(df.isnull().sum())

# Drop missing values dropna()
print(df.dropna())

# Fill missing values  with mean and meadian 

print('Updated Dataset')
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['Salary'].fillna(df['Salary'].median(),inplace=True)
print(df)



# In[24]:


# 2nd Encoding 

import pandas as pd
from sklearn.preprocessing import LabelEncoder

df=pd.read_excel('student_employee_dataset.xlsx')

df_label=df.copy()
le=LabelEncoder()
df_label['Gender_Encoded']=le.fit_transform(df_label['Gender'])
print("\n Label Encoded Data")
print(df_label[['Name',"Gender",'Gender_Encoded']])


# One-Hot-Encoding
df_Encoded=pd.get_dummies(df_label,columns=["City"])
print('\n One -Hot encoded data')
print(df_Encoded)


# In[ ]:


# 3rd feature scalling( standard_scaler and MinMax scaler)
from sklearn.preprocessing import StandardScaler

# Standard_scaler_syntax
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print(X_scaled)

# MinMax_scaler
scaler=MinMaxScaler()
X_scaled=scaler.fit_transform(X)
print(X_scaled)



# In[4]:


# feature scalling  
import pandas as pd
from sklearn.preprocessing import StandardScaler,MinMaxScaler
from sklearn.model_selection import train_test_split

Data={'Study_Hours':[3,5,6,7,8,12,14],"Test_Score":[45,60,70,75,80,85,95]}
df=pd.DataFrame(Data)

#Standard_scaler
standard_scaler=StandardScaler()
standard_scaled=standard_scaler.fit_transform(df)

print('Standard Scaler Output')
print(pd.DataFrame(standard_scaled,columns=['Study_Hours','Test_Score']))

# MinMax_Scaler
minmax_scaler=MinMaxScaler()
minmax_scaled=minmax_scaler.fit_transform(df)

print('MinMax Scaler Output')
print(pd.DataFrame(minmax_scaled,columns=['Study_Hours',"Test_Score"]))


#  4th Train_Test_Split
x=df['Study_Hours']
y=df['Test_Score']

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=2)

print('training data')
print(x_train)

print('testing data')
print(x_test)


# In[ ]:




