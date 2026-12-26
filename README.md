# House Price Prediction API

A REST API that predicts California house prices using linear regression.
I built it to practice serving and packaging an ML model.

## Tech Stack
Python, scikit-learn, pandas, FastAPI, pytest, Docker

## Project Files
| File | Purpose |
|------|---------|
| `train.py` | Trains the model and saves `model.joblib` |
| `app.py` | FastAPI app |
| `test_app.py` | API tests |
| `Dockerfile` | Builds the Docker image |

## API Endpoints
| Method | Route | Purpose |
|--------|-------|---------|
| GET | `/` | Checks that the API is running |
| POST | `/predict` | Returns the predicted price |

### Example Request
```json
{"MedInc": 5, "HouseAge": 20, "AveRooms": 6}
```
- `MedInc`: median income of the area (in $10,000s)
- `HouseAge`: median house age (years)
- `AveRooms`: average number of rooms

### Example Response
```json
{"predicted_price_usd": 240891.12}
```

## Run Locally
```bash
pip install -r requirements.txt
python train.py
python -m uvicorn app:app --reload
```
Open `/docs` to try the API in Swagger.

## Run with Docker
```bash
docker build -t house-price-api .
docker run -p 8000:8000 house-price-api
```

## Run Tests
```bash
python -m pytest
```

## Results
Baseline R² score: about 0.50

The dataset is from the 1990 California census, so prices do not reflect today's market.

## Future Improvements
- Use more features
- Try Random Forest
- Add input range checks
