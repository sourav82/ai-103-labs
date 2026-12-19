targetScope = 'resourceGroup'

@description('Azure region for the Language resource.')
param location string = resourceGroup().location

var accountName = 'ai103lang${uniqueString(resourceGroup().id)}'

resource language 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: accountName
  location: location
  kind: 'TextAnalytics'
  sku: {
    name: 'S'
  }
  properties: {
    customSubDomainName: accountName
    disableLocalAuth: true
    publicNetworkAccess: 'Enabled'
  }
}

output resourceName string = language.name
output resourceId string = language.id
output endpoint string = language.properties.endpoint
