variable "project_name" {
  description = "Name of the project"
  type        = string
  default     = "AutoDeploy Pro"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "local"

  validation {
    condition = contains(
      ["local", "development", "testing", "production"],
      var.environment
    )

    error_message = "Environment must be local, development, testing, or production."
  }
}

variable "milestone" {
  description = "Current project milestone"
  type        = string
  default     = "M8 - Terraform Fundamentals"
}
