import tkinter as tk
from tkinter import ttk, messagebox
import requests
import threading

class HavaDurumuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hava Durumu Uygulaması")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        # API Anahtarı
        self.api_key = "e6debf8b1fe437ac2887a89bfad7802e"
        
        # Başlık
        title_label = tk.Label(
            root, 
            text="🌤️ HAVA DURUMU UYGULAMASI 🌤️",
            font=("Arial", 16, "bold"),
            bg="#f0f0f0",
            fg="#333333"
        )
        title_label.pack(pady=10)
        
        # Şehir giriş frame
        input_frame = tk.Frame(root, bg="#f0f0f0")
        input_frame.pack(pady=10)
        
        label = tk.Label(
            input_frame, 
            text="Şehir Adı:",
            font=("Arial", 12),
            bg="#f0f0f0"
        )
        label.pack(side=tk.LEFT, padx=5)
        
        self.sehir_entry = tk.Entry(
            input_frame,
            font=("Arial", 12),
            width=20,
            relief=tk.SOLID,
            borderwidth=1
        )
        self.sehir_entry.pack(side=tk.LEFT, padx=5)
        self.sehir_entry.bind("<Return>", lambda e: self.hava_durumu_ara())
        
        # Arama butonu
        ara_button = tk.Button(
            input_frame,
            text="🔍 Ara",
            font=("Arial", 11, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=10,
            relief=tk.RAISED,
            command=self.hava_durumu_ara
        )
        ara_button.pack(side=tk.LEFT, padx=5)
        
        # Sonuçlar frame
        result_frame = tk.LabelFrame(
            root,
            text="Sonuçlar",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0",
            padx=15,
            pady=15
        )
        result_frame.pack(pady=15, padx=15, fill=tk.BOTH, expand=True)
        
        # Sonuçlar text widget
        self.result_text = tk.Text(
            result_frame,
            font=("Arial", 11),
            height=12,
            width=50,
            relief=tk.SOLID,
            borderwidth=1,
            state=tk.DISABLED,
            bg="#ffffff"
        )
        self.result_text.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(result_frame, command=self.result_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.result_text.config(yscrollcommand=scrollbar.set)
        
        # Durumu göster
        self.status_label = tk.Label(
            root,
            text="Hazır...",
            font=("Arial", 10),
            bg="#f0f0f0",
            fg="#666666"
        )
        self.status_label.pack(pady=5)
    
    def hava_durumu_ara(self):
        sehir = self.sehir_entry.get().strip()
        if not sehir:
            messagebox.showwarning("Uyarı", "Lütfen bir şehir adı gir!")
            return
        
        # Threading'de çalıştır (UI donmasın diye)
        thread = threading.Thread(target=self.api_cagirisi, args=(sehir,))
        thread.daemon = True
        thread.start()
    
    def api_cagirisi(self, sehir):
        self.status_label.config(text="⏳ Veri çekiliyor...")
        self.root.update()
        
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={sehir}&appid={self.api_key}&units=metric&lang=tr"
            response = requests.get(url, timeout=5)
            veri = response.json()
            
            self.result_text.config(state=tk.NORMAL)
            self.result_text.delete(1.0, tk.END)
            
            if veri.get("cod") == 200:
                durum = veri["weather"][0]["description"]
                sicaklik = veri["main"]["temp"]
                hissedilen = veri["main"]["feels_like"]
                nem = veri["main"]["humidity"]
                ruzgar = veri["wind"]["speed"]
                basinc = veri["main"]["pressure"]
                
                sonuc = f"""
{'='*45}
        {sehir.upper()} HAVA DURUMU
{'='*45}

🌡️  Sıcaklık: {sicaklik}°C
🤔 Hissedilen: {hissedilen}°C
💧 Nem: %{nem}
💨 Rüzgar Hızı: {ruzgar} m/s
🎯 Basınç: {basinc} hPa

📝 Durum: {durum.capitalize()}

{'='*45}
                """
                self.result_text.insert(1.0, sonuc)
                self.status_label.config(text="✅ Veri başarıyla alındı!", fg="#4CAF50")
            else:
                hata_mesaji = f"""
❌ HATA

Şehir bulunamadı!
Lütfen kontrol et kaptan!

API Yanıt Kodu: {veri.get("cod")}
Mesaj: {veri.get("message")}
                """
                self.result_text.insert(1.0, hata_mesaji)
                self.status_label.config(text="❌ Şehir bulunamadı!", fg="#f44336")
        
        except requests.exceptions.Timeout:
            self.result_text.config(state=tk.NORMAL)
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(1.0, "⏱️ HATA: Bağlantı zaman aşımına uğradı!")
            self.status_label.config(text="❌ Bağlantı zaman aşımı!", fg="#f44336")
        
        except requests.exceptions.ConnectionError:
            self.result_text.config(state=tk.NORMAL)
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(1.0, "🌐 HATA: İnternet bağlantısı yok!")
            self.status_label.config(text="❌ Bağlantı hatası!", fg="#f44336")
        
        except Exception as e:
            self.result_text.config(state=tk.NORMAL)
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(1.0, f"⚠️ HATA:\n{str(e)}")
            self.status_label.config(text="❌ Bir hata oluştu!", fg="#f44336")
        
        finally:
            self.result_text.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = HavaDurumuApp(root)
    root.mainloop()
