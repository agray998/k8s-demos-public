#!/bin/bash

kubectl create deploy web --image=nginx --replicas=3
kubectl expose deploy web --port=80

kubectl create deploy proxy --image=$repo/secapp --replicas=3
kubectl expose deploy proxy --port=8000 --type=NodePort
