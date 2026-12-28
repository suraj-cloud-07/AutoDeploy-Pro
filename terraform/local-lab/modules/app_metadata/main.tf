locals {
  project_prefix = "${var.project_name}-${var.environment}"

  metadata = {
    Project     = var.project_name
    Environment = var.environment
    Milestone   = var.milestone
    ManagedBy   = "Terraform"
  }
}

resource "terraform_data" "metadata" {
  input = {
    project_prefix = local.project_prefix
    metadata       = local.metadata
  }
}
