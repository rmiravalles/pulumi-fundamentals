"""A Random Python Pulumi program"""

import pulumi
import pulumi_random as random

# Read the required prefix from Pulumi stack configuration.
# The myPrefix key is intentionally unset in the first preview.
config = pulumi.Config()
my_prefix = config.get("myPrefix")
my_password = config.require_secret("myPassword")
my_service = config.require_object("myService")

username = random.RandomPet("username", prefix=my_prefix)

pulumi.export("name", username.id)
pulumi.export("password", my_password)
pulumi.export("serviceName", my_service["name"])
pulumi.export("servicePort", my_service["port"])
