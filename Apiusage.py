

import requests
import json

urll = "https://wttr.in/?format=j1"
x = requests.get(urll)

y = x.json()
for i,j in y.items():
    print(f"{i}:{j}")
