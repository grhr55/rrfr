import time
import requests
from pymongo import MongoClient

# ==== Настройка сайтов ====
# Добавляйте сюда свои сайты с API и MongoDB
sites = [
    {
        "name": "Site1",
        "api": "https://fourfeef.onrender.com/avto/darc",
        "mongo_uri": "mongodb+srv://Ros:1234@cluster0.oy2npye.mongodb.net/Ros?retryWrites=true&w=majority&appName=Cluster0"
    },
    {
        "name": "Site2",
        "api": "https://rrfe.onrender.com/portfol/porf",
        "mongodb+srv://Rostik:1234@cluster0.gtudrbn.mongodb.net/Rost?retryWrites=true&w=majority&appName=Cluster0"
    },
    # можно добавить Site3, Site4 и так далее
]

PING_INTERVAL = 300  # время между пингами в секундах (5 минут)
LOG_FILE = "keep_alive.log"

# ==== Функция логирования ====
def log(message):
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
    print(f"[{timestamp}] {message}")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{timestamp}] {message}\n")

# ==== Подключение к MongoDB ====
def ping_mongo(uri):
    try:
        client = MongoClient(uri, serverSelectionTimeoutMS=5000)
        db = client.get_database()
        db.list_collection_names()  # простой запрос
        return True
    except Exception as e:
        log(f"MongoDB ошибка: {e}")
        return False

# ==== Пинг API ====
def ping_api(url):
    try:
        res = requests.get(url, timeout=30)
        if res.status_code == 200:
            return True
        else:
            log(f"API ответ {res.status_code} для {url}")
            return False
    except Exception as e:
        log(f"API ошибка: {e}")
        return False

# ==== Основной цикл ====
while True:
    for site in sites:
        log(f"Проверка сайта {site['name']}")
        
        # API
        if ping_api(site['api']):
            log(f"{site['name']} API OK")
        else:
            log(f"{site['name']} API ПРОБЛЕМА")

        # MongoDB
        if ping_mongo(site['mongo_uri']):
            log(f"{site['name']} MongoDB OK")
        else:
            log(f"{site['name']} MongoDB ПРОБЛЕМА")

    log(f"Ждём {PING_INTERVAL} секунд до следующей проверки...\n")
    time.sleep(PING_INTERVAL)
    
    
    
    
