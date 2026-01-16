import psutil
import time
import requests 
import sys


SUNUCU_ADRESI = "http://127.0.0.1:5000/rapor-et"

def ajan_baslat():
    print("sunucu aranıyor")
    
    try:
        while True:
            # veri giris
            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent
            
            veri_paketi = {
                "cpu": cpu,
                "ram": ram
            }
            
            try:
                # veri yolama (timeout eklendi)
                yanit = requests.post(SUNUCU_ADRESI, json=veri_paketi, timeout=5)
                
                if yanit.status_code == 200:
                    print(f"✅ Gönderildi -> CPU: %{cpu} | RAM: %{ram}")
            
            except requests.exceptions.RequestException as e:
                # sunucu kapali uyarisi
                print(f" Sunucuya ulaşılamıyor! Hata: {e}")
            
            time.sleep(2)
    except KeyboardInterrupt:
        print("\n kullanıcı tarafından durduruldu.")
        sys.exit(0)

if __name__ == "__main__":
    ajan_baslat()