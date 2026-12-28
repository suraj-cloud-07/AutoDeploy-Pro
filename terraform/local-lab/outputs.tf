output "project_name" {
  description = "Name of the AutoDeploy Pro project"
  value       = var.project_name
}

output "deployment_environment" {
  description = "Current deployment environment"
  value       = var.environment
}

output "current_milestone" {
  description = "Current Terraform learning milestone"
  value       = var.milestone
}

output "replacement_resource_id" {
  description = "ID of the replacement testing resource"
  value       = terraform_data.replacement_lab.id
}

output "project_prefix" {
  description = "Combined project and environment name"
  value       = local.project_prefix
}

output "common_tags" {
  description = "Reusable project metadata"
  value       = local.common_tags
}

output "module_project_prefix" {
  description = "Project prefix returned by the app_metadata module"
  value       = module.app_metadata.project_prefix
}

output "module_metadata" {
  description = "Metadata returned by the app_metadata module"
  value       = module.app_metadata.metadata
}

output "module_resource_id" {
  description = "Resource ID returned by the app_metadata module"
  value       = module.app_metadata.resource_id
}
