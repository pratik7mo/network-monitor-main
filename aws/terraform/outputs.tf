output "instance_id" {
  description = "EC2 instance ID (for aws ec2_service.py)"
  value       = aws_instance.network_monitor.id
}

output "public_ip" {
  description = "Public IP — add to PING_HOSTS in config.py"
  value       = aws_instance.network_monitor.public_ip
}

output "ssh_command" {
  description = "SSH into the instance (Ubuntu user)"
  value       = "ssh -i ${var.key_name}.pem ubuntu@${aws_instance.network_monitor.public_ip}"
}

output "aws_region" {
  description = "Set AWS_REGION in config.py to this value"
  value       = var.aws_region
}
