# AI Web App (EKS + ECR) — Ready-to-deploy

## What is included
- FastAPI sample AI inference app
- Dockerfile (multi-stage)
- pytest tests
- Kubernetes manifests: Namespace, Deployment, Service (LoadBalancer), HPA
- GitHub Actions CI/CD pipeline (tests → build → push → deploy)

## Quick instructions

1. Update the image name in `k8s/deployment.yaml` replacing:
   `<ECR_REGISTRY>/<REPO>:<TAG>` with your image (e.g. 123456789012.dkr.ecr.us-east-1.amazonaws.com/ai-web-app:latest)

2. Build & push locally (optional):
   ```bash
   aws ecr get-login-password --region <region> | docker login --username AWS --password-stdin <ACCOUNT>.dkr.ecr.<region>.amazonaws.com
   docker build -t ai-web-app:latest .
   docker tag ai-web-app:latest <ACCOUNT>.dkr.ecr.<region>.amazonaws.com/ai-web-app:latest
   docker push <ACCOUNT>.dkr.ecr.<region>.amazonaws.com/ai-web-app:latest
   ```

3. Deploy to EKS (make sure kubectl is configured):
   kubectl apply -f k8s/namespace.yaml
   kubectl apply -f k8s/deployment.yaml -n ai-prod
   kubectl apply -f k8s/service-lb.yaml -n ai-prod
   kubectl apply -f k8s/hpa.yaml -n ai-prod

4. Get the external ELB DNS (after Service of type LoadBalancer is provisioned):
   kubectl get svc ai-web-lb -n ai-prod --watch

5. Smoke test (once ELB IP/hostname is ready):
   curl http://<EXTERNAL_LB_DNS>/health
   curl -X POST -H "Content-Type: application/json" -d '{"text":"hello"}' http://<EXTERNAL_LB_DNS>/infer

## Notes
- The Service type LoadBalancer will create an AWS ELB (classic or network depending on cluster config).
- Replace image placeholder before applying or let GitHub Actions replace during deploy.
