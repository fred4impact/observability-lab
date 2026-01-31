```bash 

#Install kind
curl -Lo ./kind https://kind.sigs.k8s.io/dl/v0.22.0/kind-linux-amd64
chmod +x kind
sudo mv kind /usr/local/bin/

# check version
kind version

# create cluster 
kind create cluster --config kind/kind-cluster.yaml
kubectl cluster-info

# after any script installation to run
chmod +x scripts/install-monitoring.sh
./scripts/install-monitoring.sh

# Access Grafanaa
kubectl port-forward svc/kube-prom-grafana 3000:80 -n monitoring

# get password
kubectl get secret kube-prom-grafana -n monitoring \
  -o jsonpath="{.data.admin-password}" | base64 --decode


```