import pickle

model, scaler, encoder = pickle.load(open('model.pkl', 'rb'))

print("Model type is:", type(model))
