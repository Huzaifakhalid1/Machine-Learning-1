import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_csv("headbrain.csv")
df.head()

x = df['Head Size(cm^3)'].values
y = df['Brain Weight(grams)'].values

x_sum = np.sum(x)
x_squared_sum=np.sum(x*x)
n = len(x)
print("sum of x:",x_sum) #eeeee
print("Sum of x squared:", x_squared_sum)
print("Length of x :",n)

n = len(x)
#calculating cross_deviation..
numer = n*n*np.sum(x*y)-np,sum(x)*np.sum(y)
denom= n*np.sum(x*x)-(np.sum(x))**2
w1 = numer/denom
w0=(np.sum(y)-w1*(np.sum(x)))/n
w1,w0

max_x = np.max(x)
min_x = np.min(x)

x1 = np.linespace(min_x,max_x)
y1 = w0 + w1 * x1
plt.plot(x1,y1,color='red',label='Regression Line')
plt.scatter(x,y,c='green',label='Scatter Plot')
plt.xlabel('Head Size in cm3')
plt.ylabel('Brain Weight in grams')
plt.legend()
plt.show()


rmse = 0
for i in range(n):
    y_pred = w0 + w1 * x[i]
    rmse += (y[i] - y_pred) ** 2

rmse = np.sqrt(rmse / n)
print("RMSE =", rmse)


ss_tot = 0
ss_res = 0
y_mean = np.mean(y)

for i in range(n):
    y_pred = w0 + w1 * x[i]
    ss_tot += (y[i] - y_mean) ** 2
    ss_res += (y[i] - y_pred) ** 2

r2 = 1 - (ss_res / ss_tot)
print("R2 Score =", r2)




