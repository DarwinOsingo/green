import os 
import json
from datetime import datetime 
DATA_FILE = "tasks.json"
def load_tasks ():
    if not os.path.exists(DATA_FILE):
        return{},1
    