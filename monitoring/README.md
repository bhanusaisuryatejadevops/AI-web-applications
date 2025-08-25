Prometheus & Grafana (recommended install via Helm)

Example (run locally with kubectl configured for your cluster):

helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo add grafana https://grafana.github.io/helm-charts
helm repo update
kubectl create ns monitoring
helm install kube-prometheus prometheus-community/kube-prometheus-stack -n monitoring --set grafana.adminPassword='ChangeMe' --set prometheus.prometheusSpec.retention="15d"

After install:
- Add a ServiceMonitor for the app (/metrics endpoint) if required by your Prometheus Helm chart.
- Grafana will be available via port-forward or service depending on chart config.
