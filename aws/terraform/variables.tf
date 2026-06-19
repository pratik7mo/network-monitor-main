variable "aws_region" {
  description = "AWS region for EC2 (must match config.py AWS_REGION)"
  type        = string
  default     = "ap-south-1"
}

variable "instance_name" {
  description = "Name tag for the EC2 instance"
  type        = string
  default     = "network-monitor"
}

variable "instance_type" {
  description = "EC2 instance type (t3.micro recommended for newer AWS accounts)"
  type        = string
  default     = "t3.micro"
}

variable "key_name" {
  description = "Name for the SSH key pair created in AWS"
  type        = string
  default     = "network-monitor-key"
}

variable "ssh_allowed_cidr" {
  description = "Your public IP in CIDR form for SSH access, e.g. 203.0.113.10/32"
  type        = string
}

variable "allow_ping" {
  description = "Allow ICMP ping to the instance (for monitor ping checks)"
  type        = bool
  default     = true
}
