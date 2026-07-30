from tensorflow.keras.models import load_model

model = load_model("oral_cancer_model.keras")

model.summary()
for layer in model.layers:
    print(layer.name)
print(model.layers[-3].name)