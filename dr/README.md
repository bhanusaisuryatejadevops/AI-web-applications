Disaster Recovery - Velero & EBS snapshots

Velero (backup k8s resources and volumes)
- Install velero with the AWS plugin and an S3 bucket to store backups.
- Example installation reference: https://velero.io/docs/v1.10/basic-install/

Example backups:
  velero backup create ai-prod-backup --include-namespaces ai-prod
  velero restore create --from-backup ai-prod-backup

EBS snapshots (example script to snapshot PVC-backed volumes or EBS ids)
- Use AWS CLI to create snapshots and tag them for retention.
