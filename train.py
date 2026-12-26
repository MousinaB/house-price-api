import joblib
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split

data = fetch_california_housing(as_frame=True)
X = data.data[["MedInc", "HouseAge", "AveRooms"]]  # income, house age, rooms
y = data.target  # price in units of $100,000

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

print("R2 score:", r2_score(y_test, model.predict(X_test)))
joblib.dump(model, "model.joblib")
