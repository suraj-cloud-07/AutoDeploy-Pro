terraform {
  required_version = ">= 1.4.0"
}

data "terraform_remote_state" "local_lab" {
  backend = "local"

  config = {
    path = "../terraform.tfstate"
  }
}

output "existing_project_name" {
  description = "Project name read from the existing Terraform state"
  value       = data.terraform_remote_state.local_lab.outputs.project_name
}

output "existing_environment" {
  description = "Environment read from the existing Terraform state"
  value       = data.terraform_remote_state.local_lab.outputs.deployment_environment
}

output "existing_module_prefix" {
  description = "Module project prefix read from the existing Terraform state"
  value       = data.terraform_remote_state.local_lab.outputs.module_project_prefix
}
output "current_workspace" {
  description = "Currently selected Terraform workspace"
  value       = terraform.workspace
}
locals {
  workspace_settings = {
    default = {
      environment   = "local"
      instance_size = "small"
    }

    development = {
      environment   = "development"
      instance_size = "small"
    }

    testing = {
      environment   = "testing"
      instance_size = "medium"
    }

    production = {
      environment   = "production"
      instance_size = "large"
    }
  }

  selected_settings = local.workspace_settings[terraform.workspace]
}

output "selected_environment" {
  description = "Environment selected by the Terraform workspace"
  value       = local.selected_settings.environment
}

output "simulated_instance_size" {
  description = "Simulated infrastructure size based on workspace"
  value       = local.selected_settings.instance_size
}
