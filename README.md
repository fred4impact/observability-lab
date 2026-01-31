# DevOps Monitoring

A hands-on observability lab for demo  monitoring, SLOs, and alerting on Kubernetes.

## What’s in this repo

- **Sample app** — FastAPI service exposing Prometheus metrics (request count, latency) and endpoints: `/`, `/error`, `/metrics`.
- **Kubernetes** — Manifests for deployment, service, and ServiceMonitor (Prometheus scraping).
- **Monitoring stack** — Prometheus alert rules, SLO rules (availability, latency, error rate), and Helm values for kube-prometheus, Loki, and Tempo.
- **Kind** — Local cluster config and scripts to set up the cluster, install monitoring, deploy the app, and run chaos tests.

## Quick start

1. Install [kind](https://kind.sigs.k8s.io/) and create the cluster:  
   `kind create cluster --config observability-lab/kind/kind-cluster.yaml`
2. Run the install script:  
   `./observability-lab/scripts/install-monitoring.sh`
3. Port-forward Grafana:  
   `kubectl port-forward svc/kube-prom-grafana 3000:80 -n monitoring`
4. Get the admin password:  
   `kubectl get secret kube-prom-grafana -n monitoring -o jsonpath="{.data.admin-password}" | base64 --decode`

See **observability-lab/docs/installation.md** for full steps.
