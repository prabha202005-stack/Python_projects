import json
x='{"name":"prabha","age":"19","city":"chennai"}'
y=json.loads(x)
print(y["age"])