#dictonary a new data type in python
onepiece = {
    "Luffy": "Straw Hat pirates",
    "whitebeard": "Whitebeard pirates",
    "Law": "Heart pirates",
    "kid": "Kid pirates",}

for c in onepiece:
    print(c, "is the captain of", onepiece[c])

#list of dictonaries
onepiece_list = [
    {"name": "Luffy", "Ship": "Thousand Sunny", "power": "Gum Gum fruit"},
    {"name": "whitebeard", "Ship": "Moby Dick", "power": "Gura Gura fruit"},
    {"name": "Law", "Ship": "Polar Tang", "power": "Ope Ope fruit"},
    {"name": "kid", "Ship": "Kid Pirates Ship", "power": "Jiki Jiki fruit"},
]

for c in onepiece_list:
    print(c["name"], "is the captain of", c["Ship"], "and has the power of", c["power"])