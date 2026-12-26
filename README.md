# house-price-api
House price prediction REST API using scikit-learn, FastAPI and Docker
# House Price Prediction API

A REST API that predicts California house prices with a linear regression model.

## Tech stack
Python, scikit-learn, FastAPI, pytest, Docker

## Input
- MedInc: median income of the area (in $10,000s)
- HouseAge: median house age (years)
- AveRooms: average number of rooms

## Run locally
```
pip install -r requirements.txt
python train.py
python -m uvicorn app:app --reload
```
Open `/docs` to try the API.

## Run with Docker
```
docker build -t house-price-api .
docker run -p 8000:8000 house-price-api
```

## Test
```
python -m pytest
```

## Results
Baseline R2 score: about 0.50

## Future improvements
More features, Random Forest, input range checks
