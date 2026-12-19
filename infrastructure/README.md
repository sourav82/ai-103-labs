# Lesson 01 infrastructure

The manually dispatched workflow creates a dedicated resource group and one Azure Language resource (standard `S` tier), with a custom endpoint and key-based authentication disabled. It creates **no Foundry project or model deployment**. It is an introductory example, not production network architecture: the endpoint is public and protected by Microsoft Entra ID and Azure RBAC.

Resource group name: `rg-ai103-<GitHub repository numeric ID>-01`. The workflow checks ownership tags and refuses to modify an existing group without the expected tags. These tags are a guardrail, not an authorization boundary: anyone with permission to edit them can change them. Never put unrelated resources in the group. **Destroy deletes the entire group and everything in it**, including resources created manually.

## One-time setup

1. Create your own GitHub repository and add this workspace's files to its root, including `.github/workflows`. The workflow must exist on the default branch to appear for manual runs.
2. In GitHub, create an environment named `ai103-lab`. Restrict deployment branches and add required reviewers if available in your GitHub plan. Protect the default branch and workflow changes. Anyone authorized to run or modify this workflow can cause Azure changes.
3. Set up an Azure identity and GitHub OIDC federation using [Microsoft's guide](https://learn.microsoft.com/en-us/azure/developer/github/connect-from-azure-openid-connect). Its federated credential must match this repository and the `ai103-lab` **environment** (subject `repo:OWNER/REPO:environment:ai103-lab`), not just a branch. Do not store a client secret.
4. Grant the identity permissions to create and delete resource groups and deploy resources. A practical starting point is **Contributor at the subscription scope**, which is broad: use a dedicated lab subscription, restrict who can run the workflow, and remove this role when finished. This workflow does not assign Azure roles. An administrator may need to register `Microsoft.CognitiveServices`.
5. Add GitHub environment secrets `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, and `AZURE_SUBSCRIPTION_ID`. These identify the federated identity and target subscription; never place tokens or client secrets in code.
6. Check that Azure Language's standard tier is available in your chosen region and subscription. Set an Azure budget alert. Alerts are not hard spending limits.

## Deploy

In GitHub **Actions → AI-103 lab infrastructure → Run workflow**, select `deploy` and your Azure region, then approve the `ai103-lab` environment if configured. Review the output for `resourceName`, `resourceId`, and `endpoint`. A failed run can leave a partially created resource group; run destroy when done.

The workflow uses the subscription configured in the GitHub environment. It will reuse only a group bearing the expected repository and lab tags. Deploying again to the existing group requires the same Azure region.

## Give your local user access

Grant your signed-in local user **Cognitive Services User** at the Language resource scope through **Access control (IAM)** in the Azure portal. This requires an administrator with permission to create role assignments. The workflow's Contributor role does not grant data-plane access or role-assignment permission. Wait for role propagation, then follow [Lesson 01](../lessons/01-plan-and-prepare/README.md). Avoid granting access to everyone or copying keys into the repository.

## Destroy

Run the same workflow with `action` set to `destroy` and type `destroy` in the confirmation field. Verify that the run succeeds and that the resource group is gone in the Azure portal. Check for resources or charges outside this group and for soft-deleted Cognitive Services resources; deleted resource names may remain reserved until retention ends or a permitted purge is performed. Destroy does **not** remove the GitHub environment, Entra app/federated credential, subscription-level role assignment, budgets, or resources elsewhere. Remove those separately when no longer needed.

If GitHub Actions cannot run, an authorized administrator can delete **only the dedicated lab group** in the Azure portal after verifying its name and contents.
