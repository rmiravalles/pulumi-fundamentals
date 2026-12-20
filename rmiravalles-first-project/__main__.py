"""A first Pulumi program using the random provider."""

import pulumi
import pulumi_random as random

# Declare a virtual resource that generates a two-word pet name.
pet = random.RandomPet("my-pet", length=2)

# Make the generated name available as a stack output.
pulumi.export("petName", pet.id)
