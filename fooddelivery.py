import pandas as pd

# Read Excel File
df = pd.read_excel("food_delivery_data.xlsx")

print("FOOD DELIVERY ANALYTICS SYSTEM")
print("="*40)

# Display Dataset
print("\nDATASET:")
print(df)

# Total Revenue
print("\nTOTAL REVENUE:", df["Amount"].sum())

# Average Order Value
print("AVERAGE ORDER VALUE:", round(df["Amount"].mean(), 2))

# Highest Order
print("HIGHEST ORDER VALUE:", df["Amount"].max())

# Lowest Order
print("LOWEST ORDER VALUE:", df["Amount"].min())

# Total Orders
print("TOTAL ORDERS:", len(df))

# Top Restaurant by Revenue
print("\nREVENUE BY RESTAURANT")
restaurant_revenue = df.groupby("Restaurant")["Amount"].sum()
print(restaurant_revenue)

print("\nTOP RESTAURANT:")
print(restaurant_revenue.idxmax())

# City Wise Revenue
print("\nCITY WISE REVENUE")
city_revenue = df.groupby("City")["Amount"].sum()
print(city_revenue)

# Food Item Analysis
print("\nFOOD ITEM REVENUE")
food_revenue = df.groupby("Food_Item")["Amount"].sum()
print(food_revenue)

# Average Rating
print("\nAVERAGE RATING:", round(df["Rating"].mean(), 2))

# Best Rated Restaurant
print("\nAVERAGE RATING BY RESTAURANT")
rating_analysis = df.groupby("Restaurant")["Rating"].mean()
print(rating_analysis)

# Average Delivery Time
print("\nAVERAGE DELIVERY TIME:",
      round(df["Delivery_Time"].mean(), 2), "minutes")

# Fastest Delivery
print("FASTEST DELIVERY:",
      df["Delivery_Time"].min(), "minutes")

# Slowest Delivery
print("SLOWEST DELIVERY:",
      df["Delivery_Time"].max(), "minutes")

import matplotlib.pyplot as plt

# Revenue by Restaurant
restaurant_revenue.plot(kind="bar")
plt.title("Revenue by Restaurant")
plt.xlabel("Restaurant")
plt.ylabel("Revenue")
plt.show()

city_revenue.plot(kind="bar")
plt.title("Revenue by City")
plt.xlabel("City")
plt.ylabel("Revenue")
plt.show()

food_revenue.plot(kind="pie", autopct="%1.1f%%")
plt.title("Food Item Revenue Share")
plt.ylabel("")
plt.show()


