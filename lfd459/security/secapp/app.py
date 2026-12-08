from flask import Flask, url_for, Response
import requests

app = Flask(__name__)

@app.route('/<svc>/<port>/<path>')
def proxy(svc, port, path=''):
  return Response(requests.get(f'http://{svc}:{port}/{path if path else "index.html"}'))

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
      {'\n'.join([f"<li><a href={url_for('proxy', svc=i.get('metadata').get('name'), port=i.get('spec').get('ports')[0].get('port'), path='index.html')}>" + i.get('metadata').get('name') + "</a></li>" for i in svc.get('items', [])])}
      </ul>
    </body>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
