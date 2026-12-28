terraform {
  required_version = ">= 1.4.0"
}

resource "terraform_data" "local_provisioner_demo" {
  input = {
    project = "AutoDeploy Pro"
    purpose = "Learning Terraform local-exec"
  }

  provisioner "local-exec" {
    command = "echo 'Hello from Terraform local-exec!'"
  }
  provisioner "local-exec" {
    when    = destroy
    command = "echo 'AutoDeploy Pro resource is being destroyed!'"
  }
}

output "provisioner_resource_id" {
  description = "ID of the local provisioner demo resource"
  value       = terraform_data.local_provisioner_demo.id
}

resource "terraform_data" "continue_demo" {
  input = "Testing on_failure continue"

  provisioner "local-exec" {
    command    = "exit 1"
    on_failure = continue
  }
}
