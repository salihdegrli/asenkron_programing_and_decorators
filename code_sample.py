# B seçeneği
import time
def get_squares(n):
    return (x**2 for x in range(n))
start = time.time()
squares = get_squares(10_000_000)
end = time.time()

print(end-start)

def retry(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        for i in range(3):
            start = time.time()
            try:
                result = func(*args, **kwargs)
                return result
            except Exception as e:
                elapset = time.time()-start
                print(f"{i+1}. deneme, hata_mesaji: {e}, bekleme süresi: {elapset:.2f}s")
                return(f"{end-start} süre bekledi.")
        raise Exception("3 kez denendi ")

    return wrapper
@retry
def fetch_model_predictions(payload):
    response = requests.post("https://model-api/predict", json=payload)
    return response.json()