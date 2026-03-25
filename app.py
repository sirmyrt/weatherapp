import requests

def hava_durumu_getir(sehir):
    api_key = "e6debf8b1fe437ac2887a89bfad7802e"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={sehir}&appid={api_key}&units=metric&lang=tr"
    
    response = requests.get(url)
    veri = response.json()
    print(f"Veri çekiliyor... {sehir} için hava durumunu getiriyorum.")
    print(veri)
    if veri["cod"] == 200:
        durum = veri["weather"][0]["description"]
        sicaklik = veri["main"]["temp"]
        hissedilen = veri["main"]["feels_like"]
        nem = veri["main"]["humidity"]

        print(f"\n--- {sehir.upper()} HAVA DURUMU ---")
        print(f"Durum: {durum.capitalize()}")
        print(f"Sıcaklık: {sicaklik}°C")
        print(f"Hissedilen: {hissedilen}°C")
        print(f"Nem: %{nem}")
    else:
        print("Şehir bulunamadı, lütfen kontrol et kaptan!")

sehir_ismi = input("Hangi şehrin hava durumunu merak ediyorsun? ")
hava_durumu_getir(sehir_ismi)