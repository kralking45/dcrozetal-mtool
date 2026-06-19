import requests
import json
import time
import os
import discord

def ekran_temizle():
    os.system('cls' if os.name == 'nt' else 'clear')

banner = """\033[35m
  ██████  ███████  ██████ ██  ██ ███████  ██████  ██████   ██████ ███████ 
 ██       ██       ██      ██ ██  ██      ██    ██ ██   ██ ██      ██      
 ██   ███ █████    ██       ███   █████   ██    ██ ██████  ██      █████   
 ██    ██ ██       ██      ██ ██  ██      ██    ██ ██   ██ ██      ██      
  ██████  ██       ██████ ██  ██ ██      ██████  ██   ██  ██████ ███████ 
                                                                           
            >> GFCxFORCE HYBRID 7/24 v10.0 <<
\033[0m"""

def bot_aktif_tut(token):
    intents = discord.Intents.default()
    client = discord.Client(intents=intents)

    @client.event
    async def on_ready():
        ekran_temizle()
        print(banner)
        print(f"  \033[92m[+]\033[0m BOT Girişi Başarılı: {client.user}")
        activity = discord.Streaming(name="GFCxFORCE System", url="https://twitch.tv/ghettob3y")
        await client.change_presence(status=discord.Status.online, activity=activity)
        print(f"  \033[93m[!]\033[0m Bot şu an 7/24 aktif ve yayında.")

    try:
        client.run(token)
    except Exception as e:
        print(f"\n  \033[91m[HATA] Bot çalıştırılamadı: {e}")

def hesap_aktif_tut(token):
    url = "https://discord.com/api/v9/users/@me/settings"
    headers = {"Authorization": token, "Content-Type": "application/json"}
    data = {
        "status": "online",
        "custom_status": {"text": "GFCxFORCE Aktif Tutma Tool.", "emoji_name": "☠️"}
    }
    
    ekran_temizle()
    print(banner)
    print(f"  \033[92m[+]\033[0m Hesap API Modu Aktif.")

    while True:
        try:
            check = requests.get("https://discord.com/api/v9/users/@me", headers={"Authorization": token})
            if check.status_code == 200:
                res = requests.patch(url, headers=headers, json=data)
                print(f"\r  \033[92m[+]\033[0m Aktif: {check.json()['username']} | {time.strftime('%H:%M:%S')}", end="")
            elif check.status_code == 403:
                print("\n  \033[91m[HATA] 403 - Erişim Engellendi! Token kısıtlanmış.")
                break
            else:
                print(f"\n  \033[91m[HATA] Kod: {check.status_code}")
            time.sleep(60)
        except Exception as e:
            print(f"\n  [!] Hata: {e}")
            time.sleep(10)

if __name__ == "__main__":
    ekran_temizle()
    print(banner)
    print("  \033[95m[1]\033[0m Bot Aktif Tutma (Developer Token)")
    print("  \033[95m[2]\033[0m Hesap Aktif Tutma (User Token)")
    secim = input("\n  \033[94m[?]\033[0m Seçim: ").strip()
    token = input("  \033[94m[?]\033[0m Token: ").strip()

    if secim == "1":
        bot_aktif_tut(token)
    elif secim == "2":
        hesap_aktif_tut(token)
    else:
        print("\n  \033[91m[-] Geçersiz seçim!")