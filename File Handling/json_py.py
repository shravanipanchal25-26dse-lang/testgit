import json

'''
food_rating = {"organic dog food":2 ,"Human Food":10}
json.dumps(food_rating)
print(food_rating)

#serialization
person = {
    "name" : "izumi",
    "isTall" : True,
    "hobbies" : ["eating","sleeping","games"],
    "age" : 21,

    "address" : {
        "work": None,
        "home" : ["India","Panvel"]
    },

    "friends" : [
        {
            "name" : "warlord",
            "hobbies" : ["eating","sleeping","games"]
        },
        {
            "name" : "nabula",
            "hobbies" : ["works","eating","sleeping","games"]   
        }
    ]

}

with open("hello_person.json", mode ="w", encoding="utf-8") as write_file:
    json.dump(person,write_file)
'''
    
#deserialization

json_var ="""
{
   
    "Country": {
        "name": "INDIA",
        "Languages_spoken": [
            {
                "names": ["Hindi", "English", "Bengali", "Telugu"]
            }
        ]
    }
}
"""

var = json.loads(json_var)
print(var)
