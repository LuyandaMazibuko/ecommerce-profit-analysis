import pandas as pd
import matplotlib.pyplot as plt

#Load Data
df = pd.read_csv("data.csv")

#Clean column names 
df.columns = df.columns.str.strip()
print(df.columns)

#Calculate Profit
df["Profit"] = (df["Price"] - df["Cost"]) * df["Quantity"]
print(df)

#Calculate Margin
df["Margin (%)"] = ((df["Price"] - df["Cost"]) / df ["Cost"]) * 100

#Sort by profit 
df_sorted = df.sort_values(by="Profit", ascending=False)

#Display results
print("Product Profit\n") 
print(df_sorted)

#Best Product
best_product = df_sorted.iloc[0]["Product"]

print("\n Best Product to Focus on:")
print(best_product)

#Top 3 products
top_3 = df_sorted.head(3)

print("\n Top 3 Products")
print(top_3[["Product", "Profit"]])

#Average profit
avg_profit = df["Profit"].mean()
print(f"\n Average Profit: {avg_profit:.2f}")

#Total profit
total_profit = df["Profit"].sum()
print(f"Total Profit: {total_profit}")

df_sorted.to_csv("proft_results.csv", index=False)

#Plot profit chart
plt.figure()
plt.bar(df_sorted["Product"], df_sorted["Profit"])
plt.title("Profit by Product")
plt.xlabel("Product")
plt.ylabel("Profit")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("profit_chart.png")
plt.show()
