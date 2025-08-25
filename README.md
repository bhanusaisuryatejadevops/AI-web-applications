# AI Web App Full Package (EKS + ECR)

This package contains a ready-to-deploy AI web application with CI/CD (including Trivy scanning), Kubernetes manifests to expose via AWS ELB (Service type LoadBalancer), monitoring instructions, disaster recovery scripts, and documentation.

**Important:** Update the placeholder 321858344734.dkr.ecr.us-west-2.amazonaws.com/devops-ai-app:latest in k8s/deployment.yaml or configure GitHub Actions secrets so deploy job sets the image automatically.

**Where to start:**
1. Unzip and inspect files.
2. Update k8s/deployment.yaml image placeholder OR set up GitHub Actions secrets:
   - AWS_REGION, EKS_CLUSTER_NAME, ECR_REGISTRY, AWS_ROLE_TO_ASSUME (recommended via OIDC)
3. Push to GitHub main branch to trigger CI or run build/deploy steps manually.
