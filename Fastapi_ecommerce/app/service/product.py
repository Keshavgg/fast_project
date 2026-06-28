import json
from pathlib import Path
from typing import List,Dict

# Yeh line ensure karti hai ki hum hamesha 'app' folder ko hi base manein
BASE_DIR = Path(__file__).resolve().parent.parent

# Phir 'app' ke andar se 'data' aur 'products.json' utha lein
Data1 = BASE_DIR / "data" / "products.json"


def a1():
    if not Data1.exists():
        print(f"Checking for file at: {Data1.resolve()}")
        return ["naah"]
    
    with open(Data1,"r") as file:
        return json.load(file)
    

