from flask import Flask
import requests

app = Flask(__name__)

@app.route('/')
def home():
    f = open('/run/secrets/kubernetes.io/serviceaccount/token')
    token = f.read()
    f.close()
    auth = {"Authorization": f"Bearer {token}"}
    svc = requests.get("https://kubernetes:443/api/v1/namespaces/default/services", headers=auth, verify='/run/secrets/kubernetes.io/serviceaccount/ca.crt').json()
    return f'''
    <head>
      <title>Services</title>
    </head>
    <body>
      <ul>
      {'\n'.join(["<li>" + i.get('metadata').get('name') + "</li>" for i in svc.get('items', [])])}
      </ul>
    </body>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
