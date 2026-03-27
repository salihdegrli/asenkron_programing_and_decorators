# 1. Modeli kaydet
torch.save(model.state_dict(), "model.pt")
# veya production için:
torch.onnx.export(model, dummy_input, "model.onnx")  # daha hızlı inference

# 2. FastAPI ile serve et
from fastapi import FastAPI

app = FastAPI()

# Model bir kez yükle — her istekte yükleme! (yavaşlatır)
model = load_model("model.pt")
model.eval()


@app.post("/predict")
async def predict(payload: InputSchema):
    # 3. Preprocessing
    tensor = preprocess(payload)

    # 4. Inference
    with torch.no_grad():  # gradient hesaplama — production'da kapalı olmalı!
        output = model(tensor)

    # 5. Postprocess
    return {"prediction": output.argmax().item()}

# 6. Docker'a koy, deploy et