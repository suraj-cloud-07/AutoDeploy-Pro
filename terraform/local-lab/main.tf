terraform {
  required_version = ">= 1.4.0"
}

resource "terraform_data" "autodeploy_lab" {
  input = {
    project     = local.project_prefix
    environment = var.environment
    milestone   = var.milestone
    purpose     = "Terraform learning"
    tags        = local.common_tags
  }

  lifecycle {
    prevent_destroy = true

    ignore_changes = [
      input
    ]
  }
}

resource "terraform_data" "replacement_lab" {
  input = {
    project = local.project_prefix
    purpose = "Lifecycle replacement testing"
    tags    = local.common_tags
  }

  triggers_replace = ["replacement-v2"]

  lifecycle {
    create_before_destroy = true
  }
}
module "app_metadata" {
  source = "./modules/app_metadata"

  project_name = var.project_name
  environment  = var.environment
  milestone    = var.milestone
}
