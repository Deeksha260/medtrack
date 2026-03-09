# Security Group Configuration

## EC2 Security Group Rules

### Inbound Rules

| Type  | Protocol | Port Range | Source          | Description           |
|-------|----------|------------|-----------------|-----------------------|
| SSH   | TCP      | 22         | Your IP/32      | SSH access            |
| HTTP  | TCP      | 80         | 0.0.0.0/0       | Web traffic           |
| HTTPS | TCP      | 443        | 0.0.0.0/0       | Secure web traffic    |

### Outbound Rules

| Type        | Protocol | Port Range | Destination | Description              |
|-------------|----------|------------|-------------|--------------------------|
| All traffic | All      | All        | 0.0.0.0/0   | Allow all outbound       |

## VPC Configuration

1. Create VPC with CIDR block (e.g., 10.0.0.0/16)
2. Create public subnet (e.g., 10.0.1.0/24)
3. Create Internet Gateway and attach to VPC
4. Update route table to route 0.0.0.0/0 to IGW
5. Enable auto-assign public IP for subnet

## IAM Role for EC2

Create an IAM role with the following trust policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Service": "ec2.amazonaws.com"
      },
      "Action": "sts:AssumeRole"
    }
  ]
}
```

Attach the custom policy from `iam_policy.json`.

## Best Practices

- Use least privilege principle for IAM policies
- Restrict SSH access to specific IP addresses
- Enable VPC Flow Logs for network monitoring
- Use AWS Systems Manager Session Manager instead of SSH when possible
- Enable CloudTrail for API logging
- Rotate credentials regularly
- Use AWS Secrets Manager for sensitive data
