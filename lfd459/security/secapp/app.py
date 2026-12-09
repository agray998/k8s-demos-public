from flask import Flask, url_for, Response
import requests
from os import getenv

app = Flask(__name__)
namespace = getenv("namespace", "default")

@app.route('/<svc>/<port>/<path>')
def proxy(svc, port, path):
  return Response(requests.get(f'http://{svc}.{namespace}.svc.cluster.local:{port}/{path}'))

@app.route('/')
def home():
    f = open('/run/secrets/kubernetes.io/serviceaccount/token')
    token = f.read()
    f.close()
    auth = {"Authorization": f"Bearer {token}"}
    svc = requests.get(f"https://kubernetes:443/api/v1/namespaces/{namespace}/services", headers=auth, verify='/run/secrets/kubernetes.io/serviceaccount/ca.crt')
    if svc.status_code != 200:
      r = Response(svc)
      r.status_code = svc.status_code
      return r
    svcs = svc.json()
    data = [(s["metadata"]["name"], s["spec"]["ports"][0]["port"], s["metadata"].get("annotations", dict()).get("indexPath", "index.html")) for s in svcs.get('items', [])]
    return f'''
    <head>
      <title>Services</title>
    </head>
    <body>
      <ul>
      {'\n'.join([f"<li><a href={url_for('proxy', svc=i[0], port=i[1], path=i[2])}>" + i[0] + "</a></li>" for i in data])}
      </ul>
    </body>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
