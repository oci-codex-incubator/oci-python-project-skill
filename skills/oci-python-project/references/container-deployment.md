# OCI Container Instance deployment

Read this when a project will deploy to OCI Container Instances. Generate two project-specific scripts, `run/build-push-image.sh` and `run/deploy-container-instance.sh`, from the application's port, health endpoint, OCI authentication, registry, network, and exposure design. The scripts must do the named operation, rather than print instructions or require the user to assemble OCI JSON by hand. Treat the deployment model as a project decision; choose the simplest safe implementation for its actual network and uptime needs.

## One configuration file

All `run/*.sh` scripts load `run/.env` by default and accept `RUN_ENV_FILE=/path/to/file` as an override. Keep `run/.env.example` sourceable by `sh` and organize it with these exact headings:

- `# Required`: baseline project values. Mark each `# REQUIRED` and name the operation that needs it; a local-only requirement must not block build or deploy.
- `# Local`: local-only values, OCI SDK profile selection, and host/port settings. Mark each `# REQUIRED`, `# OPTIONAL`, or `# DEFAULT` for local running. State actual defaults.
- `# Container`: build and deploy inputs. Mark each `# REQUIRED for build`, `# REQUIRED for deploy`, `# REQUIRED for both`, `# OPTIONAL`, or `# DEFAULT`. Include only settings the generated scripts or workload read.

Keep the operator's OCI CLI profile separate from the application's local SDK profile and the deployed workload's authentication. The container commonly uses Resource Principal, which requires an appropriate dynamic group and IAM policy. If the application calls a service in a different region from its Container Instance, define those regions independently. Choose whether the OCIR tenancy namespace is explicitly configured or queried through the OCI CLI; use one method consistently. Derive the deployed image URL from the same registry host, namespace, repository, and tag as the build script rather than maintaining a second, potentially stale image setting.

A Container section usually needs:

| Purpose | Inputs to define or derive |
| --- | --- |
| Image push | OCIR host, tenancy namespace, repository, explicit release tag, container engine, registry login method; repository compartment only if the script creates or checks the repository |
| OCI target | Container Instance region and compartment OCID, availability domain, shape and size (or documented defaults), subnet OCID, optional NSG, instance name (or default) |
| Workload | image URL derived from the build settings, container port, service-specific runtime environment, Resource Principal or other image-pull/workload authentication |
| Exposure | public/private decision; Load Balancer OCID, listener, backend set, and health configuration only if the deploy script owns those changes |

Use concrete variable names in the generated example and matching names in both scripts and `run/README.md`. Do not substitute placeholder OCIDs into runnable commands; fail with a message naming the unset variable. If a value can be derived safely from another setting, document the derivation rather than asking the user to enter it twice. Values may be required for one script and unused by the other. Keep `run/.env`, local OCI config, generated secret-bearing JSON, and Docker credentials out of Git and the build context. Choose a documented delivery method for any runtime secret; OCI Container Instance environment variables can be visible to users who can inspect the container, so do not assume they are secret storage.

## Keep configuration current

Before changing or preparing a container workflow, follow [the environment workflow](environment-configuration.md). Trace inputs through application config, Docker ARG/ENV, image build/push, deployment JSON, and workload identity. Sync supported inputs into the shared example and selected ignored local file, preserving values and marking proven-unused local assignments DEFUNCT as inactive comments. Resolve uncertain SDK or external consumers before retirement. Build/push and deploy invoke read-only validation for their own inputs before work; they must not rewrite local settings or require each other's unrelated configuration. Distinguish image build inputs from deployed-runtime secrets, and never bake secrets into image layers.

## Build and push

`run/build-push-image.sh` validates its own inputs, container engine, Dockerfile, repository access, and registry authentication before build/push. Build from the repository root, tag with the fully qualified OCIR URL, and push that exact tag. Print the image URL and, when available, the pushed digest. Prefer a fresh release tag so an operator can identify the deployed build; document whether rerunning a tag repushes it or refuses to replace it. If the script creates a missing OCIR repository, look it up first, scope the create to the configured compartment, and document that permission. Otherwise state that the repository must already exist. Do not store an auth token in `.env.example` or print it.

## Deploy

`run/deploy-container-instance.sh` validates its own inputs, OCI CLI authentication/region, image existence or pullability, target compartment, availability domain, subnet/NSG, shape, and any script-owned Load Balancer resources before mutations. Generate containers, VNICs, and shape JSON in a restrictive temporary directory and remove it on exit. Pass only the application's needed runtime variables into the container; do not forward the entire operator `.env`. State how a private image can be pulled and the IAM/network prerequisites for that method.

OCI Container Instance creation requires a compartment, availability domain, shape, containers JSON, and VNICs JSON. Discover an existing instance by an unambiguous ID or project-owned name and compartment; an ignored local ID file can be a convenience, but it cannot be the only source of truth. If the intended image is already deployed, rerunning must not create a duplicate. OCI's container and Container Instance update operations do not change the image, so a new image needs an explicit replacement path. Protect the current instance: verify its identity and network before deletion, and make replacement opt-in. If a command-line override such as `OCI_REDEPLOY=true` is supported, preserve it when sourcing `run/.env` so a value in the file cannot silently cancel the one-run request. A one-at-a-time delete/create flow that requests the old private IP is a valid simple design when downtime is acceptable; that IP is not reserved and may be unavailable. A side-by-side replacement with Load Balancer cutover can avoid that risk when the project owns the backend and has capacity. Document the selected behavior, expected downtime, health check, rollback, and what to do if the new IP differs.

The Load Balancer may be managed by the script or separately. If separate, the deploy script must report the new instance's private IP and port and tell the operator exactly how to verify/update the backend; do not imply it has changed the Load Balancer. If script-owned, validate the named existing Load Balancer, listener, and backend set; update only project-owned backends, wait for health, and preserve the prior backend until the replacement is healthy. Do not silently create or change VCN, subnet, NSG, IAM, vault, or Load Balancer resources beyond the documented ownership boundary. Application-specific checks such as allowed hostnames belong in the generated project only when its HTTP stack requires them.

`run/README.md` must give the exact sequence from copying `.env.example` through local launch, OCIR login, image build/push, deployment, health verification, and rollback. State which OCI resources the scripts may create/change, which must pre-exist, required IAM permissions, network egress and ingress, deployed workload authentication, and any operator step for a separately managed Load Balancer.

Official references: [Container Instance create CLI](https://docs.oracle.com/en-us/iaas/tools/oci-cli/latest/oci_cli_docs/cmdref/container-instances/container-instance/create.html), [Container Instance update CLI](https://docs.oracle.com/en-us/iaas/tools/oci-cli/latest/oci_cli_docs/cmdref/container-instances/container-instance/update.html), [OCIR image push](https://docs.oracle.com/en-us/iaas/Content/Registry/Tasks/registrypushingimagesusingthedockercli.htm), [Load Balancer backend create CLI](https://docs.oracle.com/en-us/iaas/tools/oci-cli/latest/oci_cli_docs/cmdref/lb/backend/create.html).
