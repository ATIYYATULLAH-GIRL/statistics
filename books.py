import seaborn as sns
import numpy as np
import statistics as stats 

data=sns.load_dataset("Bestsellers.csv")
print(data.head())

print(data.dtypes)

mean_ratings=np.mean(data["User Ratings"])
print("The average rating is: ", mean_ratings)

mean_price=np.mean(data["Price"])
print(f"The average price is {mean_price}")

mean_reviews=np.mean(data["Reviews"])
print(f"The average price is {mean_reviews}")

median_ratings=np.median(data["User Ratings"])
print(f"The median ratings is {median_ratings}")

median_price=np.median(data["Price"])
print(f"The median price is {median_price}")

median_reviews=np.median(data["Reviews"])
print(f"The median reviews is {median_reviews}")

mode_ratings=stats.mode(data["User Ratings"])
print(mode_ratings)

mode_price=stats.mode(data["Price"])
print(mode_price)

mode_reviews=stats.mode(data["Reviews"])
print(mode_reviews)