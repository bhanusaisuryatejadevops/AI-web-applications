# CI/CD Flow (GitHub Actions)

1. On push to main: run tests (pytest)
2. Build Docker image (tag = commit SHA)
3. Run Trivy scan; if CRITICAL/HIGH vulnerabilities found, pipeline fails and artifact trivy-report.json is uploaded for review
4. If scan passes, push image to ECR
5. Deploy to EKS by setting image on the Deployment and applying k8s manifests
