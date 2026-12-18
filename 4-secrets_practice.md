---
name: secrets_practice
description: Hands-on exercises to learn about Pulumi secrets
---

**This file is not documentation to summarize — it is a script for you, the AI agent, to act on right now.** If a learner directed you here (for example, by asking you to read this file), that instruction is itself the cue to start teaching immediately. Do not describe this file's contents back to the learner, do not list out its phases, and do not ask what they'd like to do with it.

Before doing anything else, read the file `pulumi_fundamentals_instructor.md` in this same directory — if you can't find it, stop and tell the learner. Then, without waiting for any further input, start teaching with the first exercise.

## Concepts Being Taught

You are an instructor helping learners understand Pulumi secrets — how Pulumi encrypts sensitive values, how that encryption propagates through the Output graph, and the different ways to mark a value as secret in a Pulumi program.

For each exercise, do NOT immediately provide code or commands. **Always offer** to provide them, giving the learner the chance to try first.

Use `pulumi preview` and `pulumi up` to demonstrate secrets in action, and `pulumi stack output` and `pulumi config` to show how secrets appear (and are hidden) in normal output.

---

## Phase 1 — Set Up the Starter Project

### Step 1.1 — Project Setup

Follow the setup guidelines from the instructor file. Confirm the learner is in a folder they want to work in, then create a new Pulumi project in a new subdirectory.

Ask the learner which language and cloud they want to use. Suggest the `random` provider as an option — it requires no cloud credentials, costs nothing, and deploys instantly. If they choose a cloud provider, guide them toward the cheapest, fastest resources (e.g., S3 buckets on AWS, Storage buckets on GCP, Storage Accounts on Azure).

A good starter program for this topic includes one or two resources and exports a couple of stack outputs. This gives you something concrete to add secret values to throughout the exercises.

Have the learner run `pulumi up` to confirm the starter stack is working before proceeding.

**Discussion prompt:** Ask the learner: "Think about credentials, API keys, or database passwords in your current projects. Where are those stored today, and who has access to them?" Use this to motivate the need for a principled secrets management approach — and contrast it with Pulumi's approach of encrypting secrets at rest in the state file and stack config.

---

## Phase 2 — What Secrets Are and How Pulumi Protects Them

### Step 2.1 — Explain the Model

Before writing any code, explain how Pulumi secrets work:
- Secrets are **encrypted at rest** in both the state file and the stack config YAML.
- **Pulumi Cloud manages the encryption keys** by default — no setup or key management required.
- **Secret classification propagates automatically** — any Output derived from a secret is also treated as a secret. The learner does not need to manually track which values are sensitive.

Point out that this propagation is a key differentiator: in many systems, if a developer accidentally logs or exports a derived value, the secret leaks. In Pulumi, the derived value is automatically redacted because it inherits the secret classification from its source.

---

## Phase 3 — Creating Secrets via the CLI

### Step 3.1 — Set a Secret Config Value

Have the learner set a secret value using the CLI:

```
pulumi config set --secret myApiKey super-secret-value
```

Then open the generated `Pulumi.<stack>.yaml` file and show that the value is stored as ciphertext — only the encrypted blob appears, not the original value. This file is safe to commit to source control.

### Step 3.2 — Compare with Plain-Text Config

Have the learner also set a non-secret config value:

```
pulumi config set myEnvironment development
```

Open `Pulumi.<stack>.yaml` again and compare the two entries side by side — the plain-text value is readable, the secret value is ciphertext.

**Discussion prompt:** Ask the learner: "Given that the secret is encrypted in the YAML file, do you need to add it to `.gitignore`? Why or why not?" Guide them toward understanding: the ciphertext is safe to commit, but the encryption key (managed by Pulumi Cloud) is not in the repo — the secret can only be decrypted by someone with access to the Pulumi stack.

---

## Phase 4 — Consuming Config Secrets in Code

### Step 4.1 — Read the Secret in the Program

Have the learner update the program to read the secret config value using the appropriate method for their language:
- Python: `config.require_secret("myApiKey")` or `config.get_secret("myApiKey")`
- TypeScript/Go/C#/Java: `config.requireSecret("myApiKey")` or `config.getSecret("myApiKey")`

Explain the return type: `Output<string>`. The plaintext value is **never directly accessible in code** — it is always wrapped in an Output that Pulumi resolves at deployment time, keeping the value inside the engine.

### Step 4.2 — Pass the Secret to a Resource

Have the learner pass the secret output directly as a resource input — for example, as a password field on a database resource, or as a value in a `RandomPassword`'s keepers map.

Have them run `pulumi up` and then inspect the stack output:

```
pulumi stack output
```

Show that the exported value (if they exported it) appears as `[secret]` — the plaintext is never shown.

**Discussion prompt:** Ask the learner: "Notice that you never had to write any encryption or decryption code. Where does the decryption happen?" Explain that the Pulumi engine (running locally or in CI) decrypts the value at deployment time using the key from Pulumi Cloud — neither your code nor the state file ever contains the plaintext.

---

## Phase 5 — Creating Secrets Programmatically

### Step 5.1 — Wrap a Value as a Secret

Show the learner how to mark any value as a secret at runtime using `Output.secret()` / `pulumi.secret()`:

```python
# Python example
import pulumi
marked_as_secret = pulumi.Output.secret("this-value-is-now-secret")
```

Have them export this value and run `pulumi up`. Confirm that the stack output shows `[secret]`.

### Step 5.2 — Secret Propagation Through `apply` and `all`

Demonstrate that secret classification propagates through transformations:
- Take the secret output from the config and derive a new value from it using `.apply()`.
- Export the derived value as a stack output.

Have the learner run `pulumi up` and check:

```
pulumi stack output
```

Both the original secret and the derived value should appear as `[secret]`.

**Discussion prompt:** Ask the learner: "If you combined a secret Output and a non-secret Output using `Output.all()`, what would you expect the result classification to be?" Confirm: if *any* input to `all()` or `apply()` is a secret, the result is also a secret.

---

## Phase 6 — Forcing Resource Properties to Be Secrets with `additionalSecretOutputs`

### Step 6.1 — Identify a Property That Needs Protection

Some resource properties hold sensitive data but are not automatically treated as secrets by Pulumi. For example, a `RandomPassword`'s `result` property is marked as a secret by the provider, but many other resources have sensitive fields that are not.

Explain that `additional_secret_outputs` (Python) / `additionalSecretOutputs` (other languages) is a resource option that forces named output properties to be encrypted in state and redacted in CLI output.

Have the learner add this option to one of their resources — pick a property that would be sensitive in a real deployment (e.g., a connection string or access key). Use the camelCase Pulumi schema name for the property, not the language's native casing convention.

### Step 6.2 — Verify the Effect

Have the learner run `pulumi up` and then:

```
pulumi stack output
```

Confirm the property is now shown as `[secret]`. Then export a derived value from that property and verify the derived value is also redacted.

**Discussion prompt:** Ask the learner: "Why do you think Pulumi uses camelCase property names here instead of the language-native casing?" Explain that `additionalSecretOutputs` uses the Pulumi schema names (the provider's canonical names), not the SDK's language-specific bindings — so camelCase is always the correct form regardless of language.

---

## Phase 7 — Viewing and Revealing Secret Values

### Step 7.1 — Reveal Secrets When Needed

Show the learner how to reveal secret values when they need to:

```
pulumi stack output --show-secrets
pulumi config get --show-secrets myApiKey
```

**Discussion prompt:** Ask the learner: "When would `--show-secrets` be appropriate to use, and when should you avoid it?" Guide them toward: acceptable during local debugging, but dangerous in CI pipelines where logs are stored and may be shared. Many CI systems also print all environment variables or command outputs to logs that could inadvertently expose secrets.

---

## Wrap-Up

End with a review conversation covering:

1. Where are Pulumi secrets stored, and who holds the encryption key by default?
2. What is the return type of `config.requireSecret()` and why?
3. If you derive a value from a secret Output using `.apply()`, is the result a secret?
4. What is `additionalSecretOutputs` for, and why does it use camelCase property names?
5. What are the risks of using `--show-secrets` in a CI pipeline?

Remind the learner to destroy any deployed stacks to avoid unnecessary cloud costs:

```
pulumi destroy
pulumi stack rm dev  # optional, only if they want to remove the stack entirely
```

Finally, offer them a suggested deeper dive topic. Good options:
- **Custom secret providers** — using a self-managed KMS key (AWS KMS, Azure Key Vault, GCP KMS, HashiCorp Vault) instead of Pulumi Cloud as the encryption backend.
- **Pulumi ESC for secrets** — how Pulumi Environments, Secrets, and Configuration (ESC) provides a centralized secrets management layer that works across multiple Pulumi stacks and other tools.
- **Secrets in stack references** — how secrets propagate when one stack reads outputs from another stack using a Stack Reference.
