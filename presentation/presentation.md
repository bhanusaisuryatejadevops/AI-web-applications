# Presentation: AI Web App — Scalable Deployment on AWS EKS

Slide 1: Title & Objective (10s)
- Title: AI Web App — Scalable Deployment on AWS EKS
- Objective: Demo end-to-end deployment and CI/CD with security & DR

Slide 2: Architecture (60s)
- Diagram (verbal): GitHub Actions -> ECR -> EKS (ELB) -> Pods; Prometheus/Grafana; Velero backups
- Talk about why EKS and ELB for no-domain exposure

Slide 3: Application & Containerization (60s)
- FastAPI app, multi-stage Dockerfile, /metrics endpoint for Prometheus

Slide 4: CI/CD (90s)
- Tests -> Build -> Trivy scan -> Push -> Deploy
- Security via OIDC and immutability via commit SHA tagging

Slide 5: Scaling & K8s (60s)
- HPA config, readiness/liveness probes, resource requests/limits

Slide 6: Monitoring & Alerting (60s)
- Prometheus metrics, Grafana dashboards, sample alert rules (error rate, CPU)

Slide 7: Security (60s)
- Trivy, IAM roles, NetworkPolicy, Secrets management

Slide 8: DR Plan (60s)
- Velero backups, EBS snapshots, warm-standby cluster

Slide 9: Demo steps (30s)
- Show how to trigger CI and where to get ELB DNS for testing

Slide 10: Next steps & Q/A (30s)
- Suggest adding canary deploys, E2E tests, SLOs
