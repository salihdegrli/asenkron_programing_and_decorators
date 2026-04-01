import functools

def decorator_adi(func):
    @functools.wraps(func) # fonksiyonun adını ve docstring'ini korur
    def wrapper(*args, **kwargs):
        # ÖNCE bir şey yap
        result = func(*args, **kwargs)
        # SONRA bir şey yap
        return result
    return wrapper

#ornek
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()                    # başlamadan önce zaman al
        result = func(*args, **kwargs)         # fonksiyonu çalıştır
        end = time.time()                      # bittikten sonra zaman al
        print(f"{func.__name__} {end-start:.2f}s sürdü")
        return result
    return wrapper

@timer
def train_model(X, y):
    time.sleep(2)          # model eğitimini simüle eder
    return "model trained"

train_model("X_data", "y_data")
# Çıktı: train_model 2.00s sürdü

def retry(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        for i in range(3):
            try:
                result = func(*args, **kwargs)
                return result          # başarılıysa hemen dön, döngü bitmesin
            except Exception as e:
                print(f"Deneme {i+1} başarısız: {e}")
        raise Exception("3 denemede de başarısız oldu")
    return wrapper

@retry
def unstable_api_call():
    import random
    if random.random() < 0.7:   # %70 ihtimalle hata fırlat
        raise ConnectionError("API erişilemedi")
    return "veri geldi"

unstable_api_call()
# Deneme 1 başarısız: API erişilemedi
# Deneme 2 başarısız: API erişilemedi
# veri geldi  ✅

def retry(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):

        for i in range(5):
            start = time.time()
            try:
                result = func(*args, **kwargs)
                return result
            except Exception as e:
                elapsed = time.time()-start
                print(f"{i+1}. try, duration: {elapsed:.2f}, exaption note: {e}")
        raise Exception(f"5 time tried and failed")
    return wrapper

import functools
def timer(func):
    functools.wraps(func)
