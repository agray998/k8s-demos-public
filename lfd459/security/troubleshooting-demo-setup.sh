#!/bin/bash
kubectl run debug-pod --image=registry.k8s.io/goproxy:0.1
kubectl apply -f default-deny-egress.yaml
kubectl get po debug-pod -o wide
