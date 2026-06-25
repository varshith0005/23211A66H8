import requests
TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJNYXBDbGFpbXMiOnsiYXVkIjoiaHR0cDovLzIwLjI0NC41Ni4xNDQvZXZhbHVhdGlvbi1zZXJ2aWNlIiwiZW1haWwiOiIyMzIxMWE2Nmg4QGJ2cml0LmFjLmluIiwiZXhwIjoxNzgyMzgxMjU2LCJpYXQiOjE3ODIzODAzNTYsImlzcyI6IkFmZm9yZCBNZWRpY2FsIFRlY2hub2xvZ2llcyBQcml2YXRlIExpbWl0ZWQiLCJqdGkiOiJmNzJhMjVjZi0wODQwLTRlY2QtOTc3ZS1kYjUyNDFkY2FlN2EiLCJsb2NhbGUiOiJlbi1JTiIsIm5hbWUiOiJ2YXJzaGl0aCBnb2xsYSIsInN1YiI6IjhmOWM4YzFmLWQzOWEtNDI4MS1iNmQ2LTNkNGM0MzZhYzMyNCJ9LCJlbWFpbCI6IjIzMjExYTY2aDhAYnZyaXQuYWMuaW4iLCJuYW1lIjoidmFyc2hpdGggZ29sbGEiLCJyb2xsTm8iOiIyMzIxMWE2Nmg4IiwiYWNjZXNzQ29kZSI6ImFoWGp2cCIsImNsaWVudElEIjoiOGY5YzhjMWYtZDM5YS00MjgxLWI2ZDYtM2Q0YzQzNmFjMzI0IiwiY2xpZW50U2VjcmV0IjoielFDc3RSWWphV1RjV0RaciJ9.uIS6N6IIjVL0vcEHMT7JzkiHnIWyT2jOPXyMxjCJnsg"

url = "http://4.224.186.213/evaluation-service/logs"
headers = {
    "Authorization": f"Bearer {TOKEN}"
}
payload = {
    "stack": "backend",
    "level": "info",
    "package": "service",
    "message": "Testing log API"
}
response = requests.post(
    url,
    json=payload,
    headers=headers
)
print(response.status_code)
print(response.text)