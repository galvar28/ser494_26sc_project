#wf_ml_prediction.py
import pickle

def load(path = "models/decision_tree_model.pkl"):
    with open(path,'rb') as f:
        model = pickle.load(f)
    return model

def predict_model(model, input_x):
    return model.predict(input_x)