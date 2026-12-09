#!/bin/bash
kubectl run debug-pod --image=registry.k8s.io/goproxy:0.1
kubectl apply -f default-deny-egress.yaml
kubectl get po debug-pod -o wide
# http_proxy=<pod_ip>:8080 wget -O- http://svc_name.ns.svc.cluster.local
