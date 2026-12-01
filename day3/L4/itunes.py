#for using the requests package the helps us do api requests or fetch thing sthrough apis from the internet or anywhere in general
#json is a library used to print json files clenaly comes with python dont have to pip install
import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get(
    "https://itunes.apple.com/search?entity=song&limit=1000&term=" + sys.argv[1]
)
#print(json.dumps(response.json(), indent=2))
o = response.json()
count = 0
for r in o["results"] :
    print(r["trackName"])
    count +=1

print (count)