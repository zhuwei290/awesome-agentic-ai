import requests

if __name__=="__main__":
    response = requests.request('get', 'https://api.github.com/users/torvalds')
    print(response)
    json = response.json()
    answer = json['followers']
    print(answer)