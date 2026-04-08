from predict.model_logic import predict_output,model,model_version
from fastapi import FastAPI
from fastapi.responses import JSONResponse, RedirectResponse
from schema.user_input import UserInput
from schema.prediction_reponses import PredictionResponse
import uvicorn

app = FastAPI()



@app.get('/')
def home():
    return {"message":"insurance preiumn predict"}

@app.get('/health')
def health():
    return {'status':'OK',
            'version':  model_version,
            'model_loaded':model is not None
            }
@app.post('/predict', response_model=PredictionResponse)
def predict_premium(data: UserInput):

    input_df = {
        'bmi': [data.bmi],
        'age_group': [data.age_group],
        'lifestyle_risk': [data.lifestyle_risk],
        'city_tier': [data.city_tier],
        'income_lpa': [data.income_lpa],
        'occupation': [data.occupation]
    }

    try:
        prediction = predict_output(input_df)
        return prediction

    except Exception as e:
        return JSONResponse(status_code=500, content={"detail": "INTERNAL SERVER ERROR"})
       



if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
