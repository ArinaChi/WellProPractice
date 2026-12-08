import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import logging
from src.config import Config
from src.auth.auth import WellProAuth

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def test_auth():
    config = Config()
    auth = WellProAuth(config)
    print("\nПроверка авторизации...")
    success = auth.login()
    if success:
        print("Авторизация успешна!")
    else:
        print("Ошибка авторизации!")

if __name__ == "__main__":
    test_auth() 