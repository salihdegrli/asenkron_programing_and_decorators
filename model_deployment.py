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


#data scale edilirken fit_transform ve transform arasında büyük fark var
# fit_transform kullanlırsa model datanın standart sapması ve ortalamasını öğrenir.
# Test'e sadece transform — train'in istatistikleriyle ölçekle
# eğer test datası üzerinde uygulanırsa data leakeage olur.
# transform(X_test) → test'i train'in mean/std'siyle ölçekler model tutarlı input görür
# bu yüzden test datası üzerinde scale yapılacaksa transform fonksiyonu kullanılır


from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y)

# Önce tüm veriyi ölçekle
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.fit_transform(X_test)  # ← burada sorun!

model = LogisticRegression()
model.fit(X_train_scaled, y_train)
model.score(X_test_scaled, y_test)


from sklearn.pipeline import Pipeline

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression())
])

pipeline.fit(X_train, y_train)   # scaler sadece X_train'e fit olur
pipeline.score(X_test, y_test)   # scaler X_test'e sadece transform uygular

#`Pipeline` bu hatayı otomatik önler

# **Akılda kalması için:**
# fit_transform → sadece train setinde
# transform     → test ve production'da
# Pipeline      → bunu otomatik doğru yapar

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression()),
    ("imputer", SimpleImputer())
])

#pipeline adımları sıra ile çalısır o yüzden sırası önemlidir. önce eksik verileri doldur sonra scale et sonra model

pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="mean")),  # 1. eksikleri doldur
    ("scaler", StandardScaler()),                  # 2. ölçekle
    ("model", LogisticRegression())                # 3. eğit
])

pipeline.fit(X_train, y_train)
pipeline.score(X_test, y_test)

# **Akılda kalması için — Pipeline sırası her zaman:**
# Veri temizleme → Dönüşüm → Model
# Imputer        → Scaler  → Estimator