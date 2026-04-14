import requests

user = input("USER ?: ")

url = "https://truthsocial.com/api/v1/pepe/accounts/validate"
headers = {
    "accept-language": "ar-EG",
    "user-agent": "TruthSocialAndroid/okhttp/5.1.0/1230",
    "content-type": "application/json; charset=UTF-8",
    "accept-encoding": "gzip"
}

payload = {
    "username": user
}
#@PYAT7X
res = requests.post(url, headers=headers, json=payload)
print(res.text)
