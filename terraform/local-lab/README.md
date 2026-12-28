
# Terraform Local Lab — AutoDeploy Pro

This directory contains the hands-on Terraform exercises completed as part of Milestone 8 (M8) of AutoDeploy Pro.

The purpose of these labs is to understand Terraform's core concepts and infrastructure lifecycle before provisioning real cloud infrastructure.

**Environment:** Ubuntu on WSL2
**Terraform version used:** 1.17.1
**Infrastructure:** Local Terraform simulations
**Cloud provider:** None — AWS resources have not been created.

---

## 1. Lab objectives

The exercises cover:

- Terraform initialization and validation.
- Variables, types, and validation rules.
- Local values and outputs.
- Resource lifecycle management.
- Reusable Terraform modules.
- Terraform state management.
- Remote-state data sources.
- Terraform workspaces.
- Provisioners and failure handling.
- Safe handling of Terraform state and variable files.

## 2. Directory structure

```text
local-lab/
├── main.tf
├── variables.tf
├── terraform.tfvars.example
├── locals.tf
├── outputs.tf
├── modules/
│   └── app_metadata/
│       ├── main.tf
│       ├── variables.tf
│       └── outputs.tf
├── data-source-lab/
│   └── main.tf
└── provisioner-lab/
    └── main.tf
```

Local state files, workspace state, backups, and `.terraform` directories are generated during execution and must not be committed.

## 3. Terraform fundamentals

### Initialize the configuration

```bash
terraform init
```

Initializes the working directory and prepares the backend and required providers.

### Format configuration

```bash
terraform fmt -recursive
```

Formats Terraform files consistently.

### Validate configuration

```bash
terraform validate
```

Checks configuration syntax and internal consistency.

### Preview changes

```bash
terraform plan
```

Shows the changes Terraform intends to make.

### Apply configuration

```bash
terraform apply
```

Executes the planned changes after approval.

**Important:** Always inspect the plan before applying changes.

## 4. Variables and validation

The lab uses input variables to make the configuration reusable.

Example:

```hcl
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
```

The variable validation rule restricts the environment to four supported values.

Example variable values:

```hcl
project_name = "AutoDeploy Pro - Production Lab"
environment  = "testing"
milestone    = "M8 - Variable Testing"
```

These values are provided through a local `terraform.tfvars` file.

### Validation experiment

An unsupported environment value (`staging`) was tested.

Terraform rejected the plan because the value did not satisfy the validation condition.

This demonstrated that variable validation can prevent invalid configuration from reaching the infrastructure deployment stage.

## 5. Local values and outputs

### Local values

The `locals.tf` file defines reusable expressions:

```hcl
locals {
  project_prefix = "${var.project_name}-${var.environment}"

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
  }
}
```

Local values reduce repetition and help maintain consistent metadata.

### Outputs

The root `outputs.tf` exposes useful information, including:

- Project name.
- Deployment environment.
- Current milestone.
- Project prefix.
- Common tags.
- Module metadata.
- Resource identifiers.

Outputs make useful configuration values available after Terraform operations.

## 6. Resource lifecycle management

Terraform lifecycle rules control how resources are handled when configuration changes.

### prevent_destroy

```hcl
lifecycle {
  prevent_destroy = true
}
```

Prevents Terraform from planning destruction of the protected resource while this lifecycle rule remains in the configuration.

**Lab result:** A replacement was attempted using `triggers_replace`. Terraform rejected the destruction because `prevent_destroy` was enabled.

### ignore_changes

```hcl
lifecycle {
  ignore_changes = [
    input
  ]
}
```

Instructs Terraform to ignore changes to the selected attribute when planning updates.

**Lab result:** A configuration change to the resource input produced no update in the plan.

This rule should be used carefully because it can hide configuration drift.

### create_before_destroy

```hcl
lifecycle {
  create_before_destroy = true
}
```

Creates a replacement resource before destroying the existing resource when replacement is required.

### triggers_replace

```hcl
triggers_replace = ["replacement-v2"]
```

Changing this value triggers replacement of the `terraform_data` resource.

**Lab result:** Changing the trigger from `replacement-v1` to `replacement-v2` caused Terraform to create the replacement before destroying the old resource.

## 7. Reusable Terraform modules

The lab contains a reusable module:

```text
modules/
└── app_metadata/
    ├── main.tf
    ├── variables.tf
    └── outputs.tf
```

The module accepts:

- `project_name`
- `environment`
- `milestone`

It generates project metadata and exposes outputs such as:

- `project_prefix`
- `metadata`
- `resource_id`

The root configuration calls the module:

```hcl
module "app_metadata" {
  source = "./modules/app_metadata"

  project_name = var.project_name
  environment  = var.environment
  milestone    = var.milestone
}
```

**Lab result:** The module was initialized and applied successfully.

This demonstrates how reusable Terraform components can help organize larger infrastructure projects.

## 8. Terraform state and remote-state data sources

Terraform state records the resources managed by a configuration and their associated information.

The data-source lab demonstrates reading outputs from the parent local lab.

Example:

```hcl
data "terraform_remote_state" "local_lab" {
  backend = "local"

  config = {
    path = "../terraform.tfstate"
  }
}
```

An output can then reference the parent state's exported values:

```hcl
output "existing_project_name" {
  description = "Project name read from the existing Terraform state"
  value       = data.terraform_remote_state.local_lab.outputs.project_name
}
```

### Lab results

The data-source lab successfully retrieved:

- Existing project name.
- Existing deployment environment.
- Module project prefix.

The parent lab's environment was reported as `testing`.

**Security note:** A remote-state consumer with access to the state can potentially access the entire state snapshot, not just its outputs. Protect state access accordingly.

## 9. Terraform workspaces

Workspaces provide separate state snapshots for the same configuration.

The following workspaces were created in the data-source lab:

```text
default
development
testing
production
```

### Workspace commands

List workspaces:

```bash
terraform workspace list
```

Show the current workspace:

```bash
terraform workspace show
```

Create a workspace:

```bash
terraform workspace new development
```

Switch workspace:

```bash
terraform workspace select production
```

### Workspace-specific settings

The lab uses a local map to simulate different environment settings:

| Workspace | Environment | Simulated size |
|---|---|---|
| default | local | small |
| development | development | small |
| testing | testing | medium |
| production | production | large |

These values are simulated outputs, not real cloud infrastructure sizes.

**Lab result:** Workspace switching and environment-specific output selection were tested successfully.

**Important:** Workspaces isolate state snapshots, but they do not provide strong security or account isolation. Separate production environments should use appropriate account, permission, and state-backend boundaries.

## 10. Terraform provisioners

Provisioners execute commands during resource creation or destruction.

The lab uses the built-in `terraform_data` resource with `local-exec`.

### Creation-time provisioner

```hcl
provisioner "local-exec" {
  command = "echo 'Hello from Terraform local-exec!'"
}
```

**Lab result:** The command executed successfully when the resource was created.

Creation-time provisioners normally run during resource creation or replacement, not on every unchanged apply.

### Destroy-time provisioner

```hcl
provisioner "local-exec" {
  when    = destroy
  command = "echo 'AutoDeploy Pro resource is being destroyed!'"
}
```

**Lab result:** The destroy-time command executed successfully when its resource was removed while the provisioner was still present in the configuration.

A destroy-time provisioner can be skipped in certain situations, including when its resource configuration is removed before Terraform plans the destruction.

### Failure handling

The lab tested:

```hcl
provisioner "local-exec" {
  command    = "exit 1"
  on_failure = continue
}
```

The command failed, but Terraform continued applying the configuration.

The default behavior is:

```hcl
on_failure = fail
```

A failed creation-time provisioner can cause the resource to become tainted, meaning Terraform may plan to replace it later.

**Important:** Terraform does not guarantee a global rollback of all operations when a provisioner fails.

### Provisioner best practices

Provisioners should be considered a last resort.

Prefer:

- Native Terraform resources.
- Cloud-init.
- Configuration management tools.
- Dedicated automation systems.

These approaches are generally more predictable and easier to maintain.

## 11. Validation and testing

The local labs were checked using:

```bash
terraform fmt -check -recursive terraform/
```

Inside the relevant lab directories:

```bash
terraform validate
terraform plan
```

The exercises demonstrated:

- Successful initialization and validation.
- Successful formatting checks.
- Successful plan and apply operations.
- Variable validation rejecting an unsupported value.
- Lifecycle protection and replacement behavior.
- Module initialization and application.
- Remote-state output retrieval.
- Workspace-specific output selection.
- Provisioner execution and failure handling.
- No unexpected changes in the final local lab plan.

## 12. State and secret protection

Terraform state may contain sensitive infrastructure details and values.

The repository `.gitignore` protects:

```gitignore
.terraform/
*.tfstate
*.tfstate.*
*.tfplan
*.tfvars
!*.tfvars.example
```

The repository includes `terraform.tfvars.example` as a safe template.

Actual local variable files and state files should remain untracked.

Never commit:

- AWS access keys.
- Secret tokens.
- Passwords.
- Sensitive `.tfvars` files.
- Terraform state files.

## 13. Cost safety

All exercises documented here use Terraform's built-in `terraform_data` resource.

- No AWS provider was required.
- No EC2 instances were created.
- No VPCs or other AWS resources were provisioned.
- No AWS infrastructure charges were generated by these labs.

The next stage will introduce AWS provider configuration and cloud infrastructure with cost checks before any billable operation.

## 14. Key takeaways

By completing these labs, the following Terraform concepts were practised:

1. Terraform's initialization, validation, planning, and application workflow.
2. Typed variables and validation rules.
3. Local values and outputs.
4. Reusable modules.
5. Resource lifecycle behavior.
6. State management and remote-state data sources.
7. Workspace-based state separation.
8. Provisioner execution and failure handling.
9. State-file protection and cost-aware infrastructure planning.

## 15. Next steps

The next stage of M8 will move toward AWS infrastructure provisioning.

Planned topics:

- AWS provider configuration.
- Secure authentication.
- Region and provider settings.
- Terraform-managed networking.
- Compute infrastructure.
- Outputs and infrastructure validation.
- Cost monitoring and cleanup.

**Current milestone status:** Local Terraform learning labs completed. AWS deployment remains pending.

---

*AutoDeploy Pro — Cloud & DevOps Portfolio Project*
