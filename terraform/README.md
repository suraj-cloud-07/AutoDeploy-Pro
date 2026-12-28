
# AutoDeploy Pro — Terraform Infrastructure as Code

Part of **AutoDeploy Pro**, a portfolio project demonstrating modern Cloud, DevOps, and DevSecOps practices.

## Overview

This milestone introduces **Infrastructure as Code (IaC)** using Terraform. The goal is to build a solid understanding of Terraform configuration, state management, reusable modules, workspaces, data sources, lifecycle rules, and provisioners before moving to cloud infrastructure.

The initial exercises use Terraform's built-in `terraform_data` resource. This allows the core Terraform concepts to be practised locally without provisioning billable AWS infrastructure.

> **Current status:** Local Terraform learning labs completed. AWS infrastructure deployment has not yet been performed.

## Learning objectives

- Understand Terraform configuration and the plan/apply workflow.
- Define and validate input variables.
- Use local values and outputs to organize configuration.
- Create reusable Terraform modules.
- Understand resource lifecycle rules.
- Work with Terraform state and remote-state data sources.
- Use workspaces to maintain separate state snapshots.
- Understand provisioners and their limitations.
- Apply safe state-file and secret-handling practices.
- Prepare for AWS infrastructure provisioning.

## Architecture and lab structure

```text
AutoDeploy Pro
└── terraform/
    ├── README.md
    └── local-lab/
        ├── main.tf
        ├── variables.tf
        ├── terraform.tfvars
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

The local lab is organized into focused exercises:

| Area | Concepts practised |
|---|---|
| Fundamentals | `terraform init`, `validate`, `plan`, and `apply` |
| Variables | Typed input variables and validation |
| Locals and outputs | Reusable expressions and exported values |
| Modules | Reusable configuration and module outputs |
| Lifecycle | `prevent_destroy`, `ignore_changes`, and `create_before_destroy` |
| Data sources | Reading outputs from another local state |
| Workspaces | Separate state snapshots for environments |
| Provisioners | `local-exec`, destroy-time provisioners, and failure handling |

## Terraform workflow

The standard Terraform workflow used in these labs is:

```bash
terraform init
terraform fmt -recursive
terraform validate
terraform plan
terraform apply
```

- `init` initializes the working directory and downloads required providers when applicable.
- `fmt` formats Terraform configuration.
- `validate` checks configuration syntax and internal consistency.
- `plan` previews proposed infrastructure changes.
- `apply` executes the approved changes.

Always inspect a plan before applying it.

## Important concepts demonstrated

### Variables, locals, and outputs

Input variables make configurations reusable. Local values help avoid repeating expressions, while outputs expose useful information from a configuration or module.

### Modules

The `app_metadata` module demonstrates how related configuration can be packaged into a reusable component with clearly defined inputs and outputs.

### Resource lifecycle

The labs demonstrate:

- `prevent_destroy` to reject planned destruction of protected resources.
- `ignore_changes` to ignore selected configuration differences.
- `create_before_destroy` to create a replacement before destroying the old resource.
- `triggers_replace` to demonstrate replacement behavior.

These rules must be selected carefully because they influence how Terraform handles changes.

### State and workspaces

The labs use local state to explore resource tracking, remote-state data sources, and workspace-specific state snapshots.

Workspaces are useful for learning and certain environment workflows, but they are not a substitute for strong production environment isolation.

### Provisioners

The provisioner exercises demonstrate creation-time and destroy-time `local-exec`, along with failure handling.

Provisioners are treated as a last resort. Native Terraform resources, cloud-init, configuration management, and dedicated automation are generally preferable.

## Validation results

The local exercises have demonstrated:

- Successful Terraform initialization and validation.
- Successful formatting checks.
- Successful plan and apply operations.
- Variable validation rejecting an unsupported environment value.
- Lifecycle replacement behavior.
- Reusable module initialization and application.
- Remote-state output retrieval.
- Workspace-specific output selection.
- Provisioner creation, destruction, and failure behavior.
- No unexpected changes in the final local lab plan.

## Cost and security considerations

- These exercises use Terraform's built-in `terraform_data` resource.
- No AWS infrastructure has been created during these local exercises.
- Local state files and `.terraform` directories must not be committed.
- Do not commit credentials, access keys, passwords, or sensitive variable values.
- Treat Terraform state as sensitive: it can contain more information than the outputs exposed by a configuration.
- Review every plan before applying it.

## Next steps

The next stage of M8 will prepare the project for AWS infrastructure provisioning, with cost controls and cleanup procedures established before any billable resources are created.

Planned topics include:

1. AWS provider configuration and authentication.
2. Provider and region selection.
3. Secure variable handling.
4. VPC and networking fundamentals through Terraform.
5. Compute and supporting infrastructure.
6. Outputs, validation, and infrastructure cleanup.
7. Cost review and verification after each lab.

**AWS deployment is a planned next step, not a completed feature of this milestone.**

---

*AutoDeploy Pro — Cloud & DevOps Portfolio Project*
