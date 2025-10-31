import pickle
from fastapi import FastAPI
from pydantic import BaseModel

model_file = 'pipeline_v1.bin'

with open(model_file, 'rb') as f_in:
    dv, model = pickle.load(f_in)

class Lead(BaseModel):
    lead_source: str
    number_of_courses_viewed: int
    annual_income: float

app = FastAPI(title='edtech score')

@app.post('/predict')
def predict(lead: Lead):

    lead_dict = lead.model_dump()

    X = dv.transform(lead_dict)
    y_pred = model.predict_proba(X)[0, 1]

    result = {
        "score_probability": float(y_pred)
    }

    return result


#uvicorn predict:app --host 0.0.0.0 --port 9696 --reload
