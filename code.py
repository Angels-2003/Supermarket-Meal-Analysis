import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("meal.csv")

print(df.columns)

#  Pivot Table: Average Meal Price & Participants by Type of Meal
pivot = df.pivot_table(
    index="Type of Meal",
    values=["Meal Price"],
    aggfunc="mean"
)
print("\n Average Meal Price & Participants by Meal Type:")
print(pivot)
print('-----------------------------')

# Pie Chart (Share of Meals by Type):

' Drop missing values in Type of Meal'
df = df.dropna(subset=["Type of Meal"])

# Count meals by type
meal_counts = df["Type of Meal"].value_counts()

# Plot pie chart
plt.figure(figsize=(7,7))
plt.pie(meal_counts, labels=meal_counts.index,
        autopct="%.1f%%", startangle=90,
        colors=["#4C72B0", "#55A868", "#C44E52"],  # nice palette
        explode=[0.02, 0.02, 0.02])  # slightly separate slices

plt.title("Share of Meals by Type : how many meals of that type exist in the dataset.")
plt.show()

#Total number of orders
total_orders = df["Order Id"].nunique()
print(f"Total number of orders: {total_orders}")

# Bar Chart (Average Meal Price per Year by Meal Type)

'Parse datetimes with timezone'
df["Date of Meal"] = pd.to_datetime(df["Date of Meal"], errors="coerce", utc=True)

# Extract year
df["Year"] = df["Date of Meal"].dt.year

# Average price per year and meal type
avg_price_type = df.groupby(["Year", "Type of Meal"])["Meal Price"].mean().unstack()

# Plot directly from pandas
ax = avg_price_type.plot(kind="bar", figsize=(12,6))

plt.title("Average Meal Price per Year by Meal Type : Shows the average price of Breakfast, Lunch, and Dinner for each year,")
plt.xlabel("Year")
plt.ylabel("Average Price")
plt.legend(title="Meal Type")

# Add value labels on top of each bar
for container in ax.containers:
    ax.bar_label(container, fmt="%.1f", fontsize=8, rotation=90)

plt.show()

# Trend of Average Meal Price Over Time (Line Chart)

meal_types = avg_price_type.columns
plt.figure(figsize=(12,8))

for i, meal in enumerate(meal_types, 1):
    plt.subplot(3, 1, i)  # 3 rows, 1 column
    plt.plot(avg_price_type.index, avg_price_type[meal], marker='o', color='#4C72B0' if meal=='Breakfast' else '#55A868' if meal=='Lunch' else '#C44E52')
    plt.title(f"{meal} Price Trend Over Years")
    plt.xlabel("Year")
    plt.ylabel("Average Price")
    plt.grid(True)
    # Add value labels
    for x, y in zip(avg_price_type.index, avg_price_type[meal]):
        if not pd.isna(y):
            plt.text(x, y + 5, str(round(y,1)), fontsize=8, ha="center")

plt.tight_layout()
plt.show()

print('-----------------------------')

'CHEAPEST MEAL '
min_price_meal = df.loc[df["Meal Price"].idxmin()]
print("Cheapest meal served:\n", min_price_meal)

print('-----------------------------')

'Most expensive meal'
max_price_meal = df.loc[df["Meal Price"].idxmax()]
print("Most expensive meal served:\n", max_price_meal)

print('-----------------------------')


# Grouped Bar Chart: Number of Meals Served per Year by Meal Type (Breakfast, Lunch, Dinner)
'Count of meals served by type each year'
meal_counts = df.groupby(["Year", "Type of Meal"])["Order Id"].count().unstack()

# Plot
ax = meal_counts.plot(kind="bar", stacked=False, figsize=(12,6), colormap="tab20")

plt.title("Number of Meals Served per Year by Type : Compares how many meals of each type,  were served each year,")
plt.xlabel("Year")
plt.ylabel("Number of Meals")
plt.legend(title="Meal Type")

# Add labels on top
for container in ax.containers:
    ax.bar_label(container, fontsize=8, rotation=90)

plt.show()
