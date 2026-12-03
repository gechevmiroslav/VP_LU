import json
person = {
    "name": "Ivan",
    "age": 20,
}
json_data = json.dumps(person)
print(json_data)