import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle

data={
    "experience":[1,2,3,4,5],
    "salary":[30000,35000,40000,45000,50000]
}
df=pd.DataFrame(data)   
X=df[["experience"]]
Y=df["salary"]  
X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2,random_state=42)
model=LinearRegression()
model.fit(X_train,Y_train)
with open("model.pkl","wb") as f:
    pickle.dump(model,f)
print("Model trained and saved as model.pkl")
