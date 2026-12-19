# Lesson 01: Plan and prepare an AI solution

**Course module:** [Plan and prepare to develop AI solutions on Azure](https://learn.microsoft.com/en-us/training/modules/prepare-azure-ai-development/). **Exam domain:** plan and manage an Azure AI solution. This lesson introduces the module's ideas; the official module has additional units and an assessment.

## 1. Choose the capability

Start with the problem and data, not a model. For example:

| Need | Starting point | Why |
| --- | --- | --- |
| Classify sentiment in customer feedback | Azure Language | A task-specific API returns a sentiment and confidence scores. |
| Draft a response using a conversation | A generative model in Foundry | It produces new text; its outputs need evaluation and safeguards. |
| Find relevant passages in a document collection | Azure AI Search | It indexes and retrieves information; grounding can supply evidence to a generative model. |
| Extract structured data from a form | Document Intelligence or Content Understanding | These support document analysis; select according to the required input and extraction workflow. |

These are starting choices, not universal answers. Compare accuracy, latency, cost, data handling, availability, and the need for human review.

## 2. Understand the components

Microsoft Foundry supports building and managing AI solutions, including model and agent workflows. Foundry Tools provides task-specific capabilities such as Language. An Azure **subscription** is a billing and access boundary; a **resource group** groups resources with a shared lifecycle; a **resource** exposes a service endpoint. A Foundry project and a deployed model are additional concepts; this first lab does not create either.

The example uses a Python SDK and Microsoft Entra credentials. `DefaultAzureCredential` looks for available credentials, including an Azure CLI sign-in. Azure RBAC must permit the selected identity to call the resource. The endpoint identifies the resource; it is not an API key.

## 3. Deploy and authorize

Follow [infrastructure setup](../../infrastructure/README.md) to deploy Lesson 01 and grant your local user the **Cognitive Services User** role. Costs may apply. Note the workflow's endpoint output; it must be the custom subdomain endpoint, not a regional endpoint, for Entra authentication.

## 4. Run the experiment

From the workspace root in PowerShell, with Python and the Azure CLI installed:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r lessons\01-plan-and-prepare\requirements.txt
az login
az account set --subscription "<your-lab-subscription-id>"
$env:AZURE_LANGUAGE_ENDPOINT = "<endpoint-from-workflow-output>"
.\.venv\Scripts\python lessons\01-plan-and-prepare\main.py "The support team resolved my issue quickly."
```

The output contains a sentiment label and three confidence scores. The exact values are determined by the service and can change. Try a negative example, a neutral statement, and a sentence with mixed sentiment. Are scores always obvious? Avoid sending private or sensitive text; it leaves your machine and is processed by Azure.

Read [main.py](main.py): find how the endpoint, credential, client, API call, document error, and response fit together. A 401/403 usually means authentication or authorization needs investigation; confirm the correct user, custom endpoint, role scope, and role propagation rather than adding a key. Other failures can be caused by networking, region, or service availability.

## 5. Responsible AI

Scores are model outputs, not facts about a person. Consider language, context, bias, privacy, mistakes, and whether a human should review high-impact decisions. Never treat a sentiment result alone as an employment, medical, or other consequential decision.

## 6. Check your understanding

1. Why choose Language instead of a generative model for this narrow classification task?
2. What is the difference between the endpoint, the signed-in identity, and its Azure role assignment?
3. Why might a seemingly confident score still require human review?
4. What is deleted when you destroy the lab resource group, and what remains outside it?

Suggested answers: (1) a purpose-built API may be simpler to integrate and evaluate, though compare actual requirements; (2) endpoint identifies the resource, identity authenticates, RBAC authorizes; (3) confidence is not a guarantee of correctness or fairness; (4) everything in that group is deleted, but external resources and identity setup remain.

## 7. Clean up

Run the `destroy` action as explained in [infrastructure setup](../../infrastructure/README.md). Verify deletion and remaining costs. Locally, sign out with `az logout` only if you intend to sign out of the Azure CLI; it may affect other work on this machine.

## Sources

- [Azure Language text analytics documentation](https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview)
- [Foundry Tools authentication](https://learn.microsoft.com/en-us/azure/ai-services/authentication)
- [AI-103 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103)
