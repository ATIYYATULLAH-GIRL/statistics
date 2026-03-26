import seaborn as sns
import numpy as np
import statistics as stats 

data=sns.load_dataset("titanic")
print(data.head())

print(data.dtypes)

mean_fare=np.mean(data["fare"])
print("The average fare is: ", mean_fare)

mean_age=np.mean(data["age"])
print(f"The average age is {mean_age}")

median_age=np.median(data["age"])
print(f"The median age is {median_age}")

median_fare=np.median(data["fare"])
print(f"The median fare is {median_fare}")

mode_class=stats.mode(data["pclass"])
print(mode_class)

mode_gender=data["sex"].value_counts().index[0]
print(mode_gender)