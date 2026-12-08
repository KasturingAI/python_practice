#!/bin/bash
set -euo pipefail

# Replace these values before running.
AWS_REGION="us-east-1"
KEY_PAIR_NAME="banking_app_ec2_key-pair_dev"
SECURITY_GROUP_ID="sg-0169bdb3c11669380"
SUBNET_ID="subnet-05719bd9eafeb250c"

aws ec2 run-instances \
  --region "$AWS_REGION" \
  --image-id resolve:ssm:/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64 \
  --instance-type t3.micro \
  --count 1 \
  --key-name "$KEY_PAIR_NAME" \
  --security-group-ids "$SECURITY_GROUP_ID" \
  --subnet-id "$SUBNET_ID" \
  --associate-public-ip-address \
  --metadata-options "HttpTokens=required" \
  --tag-specifications 'ResourceType=instance,Tags=[{Key=Name,Value=banking-dev-db}]' \
  --query 'Instances[0].InstanceId' \
  --output text