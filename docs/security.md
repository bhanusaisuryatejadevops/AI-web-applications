# Security Best Practices

- Use GitHub OIDC to assume an IAM role instead of storing long-lived AWS keys in secrets.
- Use least-privilege IAM roles for CI and node instances.
- Store sensitive config in AWS Secrets Manager or use Bitnami SealedSecrets for k8s secrets.
- Scan images with Trivy in CI.
- Enforce resource requests/limits and PodSecurity admission.
- Use NetworkPolicy to restrict traffic between pods.
