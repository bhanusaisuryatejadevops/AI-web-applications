#!/bin/bash
# Example: snapshot all volumes attached to instances with tag 'k8s-cluster=<cluster-name>'
CLUSTER_TAG_VALUE=${1:-my-eks-cluster}
REGION=${2:-us-east-1}
echo "Listing volumes for instances tagged with k8s-cluster=$CLUSTER_TAG_VALUE in $REGION"
INSTANCE_IDS=$(aws ec2 describe-instances --filters "Name=tag:k8s-cluster,Values=$CLUSTER_TAG_VALUE" --region $REGION --query 'Reservations[].Instances[].InstanceId' --output text)
for i in $INSTANCE_IDS; do
  VOLS=$(aws ec2 describe-volumes --filters "Name=attachment.instance-id,Values=$i" --region $REGION --query 'Volumes[].VolumeId' --output text)
  for v in $VOLS; do
    echo "Creating snapshot for volume $v"
    aws ec2 create-snapshot --volume-id $v --description "backup-$v-$(date +%F-%T)" --region $REGION
  done
done
