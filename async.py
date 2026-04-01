import asyncio
from time import sleep


#hatalı hali
async def fetch_data(url):
    # simüle edilmiş I/O
    await asyncio.sleep(1)
    return f"data from {url}"

async def main():
    results = []
    for url in ["url1", "url2", "url3"]:
        result = await fetch_data(url)
        results.append(result)
    return results

asyncio.run(main())


async def main():
    tasks = [fetch_data(url) for url in ["url1", "url2", "url3"]]
    results = await asyncio.gather(*tasks)
    return results


# def get_features(user_id):
#     age        = requests.get(f"/user-service/{user_id}").json()
#     purchase   = requests.get(f"/purchase-service/{user_id}").json()
#     click      = requests.get(f"/click-service/{user_id}").json()
#     # ... 7 tane daha
#     return merge(age, purchase, click, ...)

#asenkron programlamada asenkron bir fonksiyon varsa başında await kullanmak zorundayız
#asyncio fonsiyonuna bağlı sleep fonsiyonun kulanmamızın nedeni time.sleep fonksiyonu programın tamamını durduruyor
#asyncio.sleep fonksiyonu ise asenkron fonksiyonda ilgili kısmı durduruyor
#await demeden çalıştırırsak bize bir coroutine objesi döner. yani fonksiyonu çalısabilir hale getirir.
# await dediğimizde hazır obje çalısır.
#main fonksiyonu içerisinde await diyerek birden fazla fonksiyon çalıstırıyor olabiliriz.
#return edilen değerler tüm return işlemleri bittikten sonra bastırılır
async def main2():
    print("main başlatılıyor..")
    task1 = asyncio.create_task(fetch_data("url"))
    task2 = asyncio.create_task(fetch_data("url2"))

    data1 = await task1
    data2 = await task2

    print(data1, data2)

asyncio.run(main2())
#yani fonksiyonlardan birinde sleep 5 dedik birinde 3 dedik 5 sn sonra return edilen değerler bastırılır.
# hepsini aynı anda çalıştırıyor onda problem yok sonraki print işlemlerini hepsi bittiğinde bastırıyor
# await fonksiyonu ancak bir asenkron fonksiyon içerisinde yazılabileceği için main fonksiyonu olusturuluyor.
#main fonksiyonu da asenkron fonksiyon olduğu için onu da ancak asyncio.run fonksiyonunun içine atarak çalıştırabiliyoruz
#asyncio.gather fonksiyonu asyncio.creat_task fonksiyonunun yaptığı işi yapıyor
# farkı ise creat task ile tek bir task olustururken gather ile birden fazla taskı tek bir await ile başlatabiliyoruz
#await asyncio.gather(get_data(1), get_data(5), get_data(3))
#gather fonksiyonu güzel bu işleri yapıyor ama olası bi hatada hata ayıklama yapmıyor bunun yerine şöyle bir kullanım sergilenebiliyor

async def main():
    print("main başlatılıyor")
    task_list = []
    async with asyncio.TaskGroup() as tg:
        for url in ["url1","url2","url3"]:
            task = tg.create_task(fetch_data(url))
            task_list.append(task)

    for t in task_list:
        print(t.result())
#bu kod bloğunda create edilen bütün taskler aynı zamanda await ile çalıştırılmış oluyor
# ben task_listdeki bütün değerleri direk olarak result fonksiyonun çağırarak ulaşabiliyorum
#yeni bir case düşünelim örneğin bir counterımız olsun fonksiyon bu counter üzerinde işlem yapsın
counter = 0
async def get_data(second):
    global counter
    print("counter getiriliyor")
    counter += 1
    await asyncio.sleep(second)
    print(f"counter artırıldı: {counter}")

async def main3():
    await asyncio.gather(get_data(1), get_data(3), get_data(5))

#burada taskler aynı anda olusacağı için hepsi aynı anda countera erişip onu değiştirmek isticek bu da hatayı tetiklicek
#bunun önüne geçebilmek için asyncio.lock() fonksiyonu kullancaz hepsinin aynı anda erişmesini engelleyip sırayla erişmesini sağlayacagız
#bunu da şu şekilde yağıyoruz
lock = asyncio.Lock()
counter = 0
async def get_data(second):
    global counter
    async with lock:
        print("counter getiriliyor")
        counter += 1
        await asyncio.sleep(second)
        print(f"counter artırıldı: {counter}")


async def main3():
    await asyncio.gather(get_data(1), get_data(3), get_data(5))

#interpreter lock bloğuna geldiğinde her hangi bir fonksiyonun o blokla işlem yapıp yapmadıgını kontrol eder.
# eğer işlem yapan bi fonksiyon varsa bekler ve işlem bittiğinde diğerini çalıstırır. sırayla tüm fonksiyonların erişmesi sağlanır
#böylelikle olası veri kayıplarının önüne geçmiş olur


import asyncio
import aiohttp

async def fetch(session, url):
    asyncio.sleep(1)
    async with session.post(url) as response:
        return await response.json()

async def main(urls):
    async with aiohttp.ClientSession() as session:
        tasks = [
            fetch(session, url)
            for url in urls.values()
        ]
        results = await asyncio.gather(*tasks, return_exceptions=True)