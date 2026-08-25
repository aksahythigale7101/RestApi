
import requests

response=requests.get('https://jsonplaceholder.typicode.com/todos/1')
#https://wttr.in/Pune?format=j1
print(response)
print(response.json())




