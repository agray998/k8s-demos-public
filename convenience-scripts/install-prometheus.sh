#!/bin/bash
helm repo add prometheus https://prometheus-community.github.io/helm-charts
helm repo update
helm install prometheus prometheus/kube-prometheus-stack \
--set prometheus.service.type=NodePort \
--set alertmanager.service.type=NodePort \
--namespace monitoring \
--create-namespace
