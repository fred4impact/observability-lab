#!/bin/bash
set -e

kubectl create namespace monitoring || true

helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo add grafana https://grafana.github.io/helm-charts
helm repo update

helm install kube-prom prometheus-community/kube-prometheus-stack \
  -n monitoring \
  -f monitoring/values/kube-prometheus-values.yaml

helm install loki grafana/loki-stack \
  -n monitoring \
  -f monitoring/values/loki-values.yaml

helm install tempo grafana/tempo \
  -n monitoring \
  -f monitoring/values/tempo-values.yaml
