import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np
df = pd.read_csv("dataset.csv")
df = df.drop(columns=["Unnamed: 0"])
sns.set_theme(style="whitegrid")
plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(), annot=True, cmap="Greens", fmt=".2f")
plt.title("Correlation Between Advertising and Sales")
plt.tight_layout()
plt.show()
plt.figure(figsize=(8, 5))
sns.regplot(data=df, x="TV", y="Sales")
plt.title("TV Advertising vs Sales")
plt.tight_layout()
plt.show()
plt.figure(figsize=(8, 5))
sns.regplot(data=df, x="Radio", y="Sales")
plt.title("Radio Advertising vs Sales")
plt.tight_layout()
plt.show()
plt.figure(figsize=(8, 5))
sns.regplot(data=df, x="Newspaper", y="Sales")
plt.title("Newspaper Advertising vs Sales")
plt.tight_layout()
plt.show()
X = df[["TV", "Radio", "Newspaper"]]
y = df["Sales"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print("\nModel Evaluation")
print("MAE:", mean_absolute_error(y_test, y_pred))
print("RMSE:", np.sqrt(mean_squared_error(y_test, y_pred)))
print("R2 Score:", r2_score(y_test, y_pred))
plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred, color="green", alpha=0.7)
plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    color="red",
    linestyle="--"
)
plt.xlabel("Actual Sales")
plt.ylabel("Predicted Sales")
plt.title("Actual vs Predicted Sales")
plt.tight_layout()
plt.show()
residuals = y_test - y_pred
plt.figure(figsize=(8, 6))
plt.scatter(y_pred, residuals, color="purple", alpha=0.7)
plt.axhline(y=0, color="red", linestyle="--")
plt.xlabel("Predicted Sales")
plt.ylabel("Residuals")
plt.title("Residual Plot")
plt.tight_layout()
plt.show()
print("\n========== CUSTOM SALES PREDICTION ==========")
tv_budget = float(input("Enter TV advertising budget: "))
radio_budget = float(input("Enter Radio advertising budget: "))
newspaper_budget = float(input("Enter Newspaper advertising budget: "))
new_data = pd.DataFrame({
    "TV": [tv_budget],
    "Radio": [radio_budget],
    "Newspaper": [newspaper_budget]
})
predicted_sales = model.predict(new_data)
print("Predicted Sales:", round(predicted_sales[0], 2))