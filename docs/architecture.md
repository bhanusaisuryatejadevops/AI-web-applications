# Architecture

External traffic -> AWS ELB (Service type LoadBalancer) -> EKS (ai-prod namespace) -> Deployment (ai-web) -> Pods
CI/CD: GitHub Actions builds image -> Trivy scan -> Push to ECR -> Deploy to EKS
Monitoring: Prometheus (kube-prometheus-stack) -> Grafana dashboards -> Alertmanager
DR: Velero backups & EBS snapshots; for full region failure use warm-standby cluster in another region.
Security: IAM least privilege, IRSA for pods, NetworkPolicy, SealSecrets or Secrets Manager for sensitive values.
