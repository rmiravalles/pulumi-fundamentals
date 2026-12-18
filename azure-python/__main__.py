"""An Azure RM Python Pulumi program"""

import pulumi
from pulumi_azure_native import storage
from pulumi_azure_native import resources

# Create an Azure Resource Group
resource_group = resources.ResourceGroup(
    "resource_group",
    resource_group_name="pulumi-fundamentals-rg"
)

# Create an Azure Storage Account
account = storage.StorageAccount(
    "sa",
    resource_group_name=resource_group.name,
    account_name="pulumifundamentalssa",
    sku={
        "name": storage.SkuName.STANDARD_LRS,
    },
    kind=storage.Kind.STORAGE_V2,
)

# Create a Storage Container
container = storage.BlobContainer(
    "container",
    resource_group_name=resource_group.name,
    account_name=account.name,
    container_name="my-favorite-things"
)

storage.Blob(
    "blob",
    resource_group_name=resource_group.name,
    account_name=account.name,
    container_name=container.name,
    blob_name="my-favorite-thing.txt",
    source=pulumi.StringAsset("My favorite thing")
)


# Export the storage container name
pulumi.export("storage_container_name", container.name)

# Export the storage account name
pulumi.export("storage_account_name", account.name)
