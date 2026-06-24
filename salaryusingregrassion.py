import pandas as pd
from sklearn.linear_model import LinearRegression
df=pd.read_csv("salary_data.csv")
print(df)
x=df.drop(['Salary'],axis=1)
y=df[['Salary']]
model=LinearRegression()
model.fit(x,y)
m1,m2,m3,m4=model.coef_[0]
c=model.intercept_
#print(m4)
Experience=int(input("Enter the experence:"))
Education_Level=int(input("Enter the education:"))
Skills_Score=int(input("Enter the skills:"))
Projects=int(input("Enter the Projects:"))
final_salary=m1*Experience+m2* Education_Level+m3*Skills_Score +m4*Projects+c
print(final_salary)


