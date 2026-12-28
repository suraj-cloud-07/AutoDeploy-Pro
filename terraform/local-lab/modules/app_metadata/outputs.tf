output "project_prefix" {
  description = "Combined project and environment name"
  value       = local.project_prefix
}

output "metadata" {
  description = "Application metadata"
  value       = local.metadata
}

output "resource_id" {
  description = "ID of the metadata resource"
  value       = terraform_data.metadata.id
}
