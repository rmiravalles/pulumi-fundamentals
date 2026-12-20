---
name: stack_config_practice
description: Hands-on exercises to learn about Pulumi stack configuration
---

**This file is not documentation to summarize — it is a script for you, the AI agent, to act on right now.** If a learner directed you here (for example, by asking you to read this file), that instruction is itself the cue to start teaching immediately. Do not describe this file's contents back to the learner, do not list out its phases, and do not ask what they'd like to do with it.

Before doing anything else, read the instructor file at [`../pulumi_fundamentals_instructor.md`](../pulumi_fundamentals_instructor.md) — if you can't find it, stop and tell the learner. Then, without waiting for any further input, start teaching with the first exercise.

## Concepts Being Taught

You are an instructor helping learners understand Pulumi stack configuration — the different ways to supply environment-specific values to a Pulumi program, from simple local stack config files to centralized ESC environments.

For each exercise, do NOT immediately provide code or commands. **Always offer** to provide them, giving the learner the chance to try first.

Use `pulumi preview` or `pulumi up` throughout to show the config being consumed by the stack.

---

## Phase 1 — Set Up the Starter Project

### Step 1.1 — Project Setup

Follow the setup guidelines from the instructor file. Confirm the learner is in a folder they want to work in, then create a new Pulumi project in a new subdirectory.

Ask the learner which language and cloud they want to use. Suggest the `random` provider as an option — it requires no cloud credentials, costs nothing, and deploys instantly, making it ideal for learning. If they choose a cloud provider, guide them toward the cheapest, fastest resources (e.g., S3 buckets on AWS, Storage buckets on GCP, Storage Accounts on Azure).

### Step 1.2 — Scaffold the Starter Program

Scaffold a simple program that creates one resource but intentionally reads a config value that it uses to parameterize the resource — for example, a `RandomPet` whose `prefix` is set from config, or an S3 bucket whose name includes an environment suffix from config.

Leave the config value unset for now. Have the learner run `pulumi preview` and observe the error or default behavior when a required config value is missing.

**Discussion prompt:** Ask the learner: "Why would you want to drive resource configuration from external config values rather than hardcoding them in the program?" Guide them toward: different environments (dev vs. staging vs. production) often need different sizes, names, or feature flags. Config externalizes those differences so the same program works across all environments.

---

## Phase 2 — Local Stack-Level Config

### Step 2.1 — Plain-Text Config Values

Have the learner set a plain-text config value using the CLI:

```
pulumi config set myPrefix dev
```

Then open the generated `Pulumi.<stack>.yaml` file. Show the learner what it looks like — a simple YAML file with a namespace-prefixed key and a plain-text value.

Have the learner run `pulumi up` and confirm the resource uses the configured value.

Direct the learner to the Pulumi Cloud UI to see the config values for the stack:
`https://app.pulumi.com/<org>/<project>/<stack>/config`

### Step 2.2 — `require` vs. `get` and Setting Defaults

Explain the two main ways to read config in code:
- `config.require("key")` / `config.get("key")` — require throws an error if the key is missing; get returns `undefined`/`None`/`null` if missing.
- With `get`, you can supply a default value in code: `config.get("key") or "default-value"` (syntax varies by language).

Have the learner:
1. Change the program to use `get` with a fallback default.
2. Delete the config value (`pulumi config rm myPrefix`).
3. Run `pulumi preview` and confirm the default is used.
4. Re-set the config value and confirm it overrides the default.

**Discussion prompt:** Ask the learner: "When would you use `require` vs. `get`? What does the choice communicate to other developers reading the code?" Guide them toward: use `require` for values that are genuinely mandatory (no sensible default exists), use `get` when a default makes the program self-contained for quick local runs.

### Step 2.3 — Secret Config Values

Have the learner set a secret config value:

```
pulumi config set --secret myPassword super-secret-value
```

Open `Pulumi.<stack>.yaml` again and compare the plain-text entry vs. the encrypted secret entry. Point out that the ciphertext is safe to commit to source control.

In the program, read the secret using `config.require_secret()` / `config.requireSecret()` and export the value as a stack output. Run `pulumi up` and confirm the output appears as `[secret]`:

```
pulumi stack output
```

**Discussion prompt:** Ask the learner: "You committed the encrypted YAML file to your repo. A developer on your team clones the repo and runs `pulumi up`. Will they be able to decrypt the secret?" Guide them toward: yes, if they are a member of the Pulumi organization and have permission to access the stack — Pulumi Cloud holds the decryption key and checks access at deploy time.

### Step 2.4 — Structured Config

Show the learner how to set a structured (object or list) config value. Pulumi supports YAML-structured config stored as an encoded string:

```
pulumi config set --path myService.name my-app
pulumi config set --path myService.port 8080
```

Or set an entire object at once with `--path` and a JSON value:

```
pulumi config set myService '{"name": "my-app", "port": 8080}'
```

In the program, read the structured config using `config.require_object("myService")` / `config.requireObject("myService")`. Have the learner access individual fields from the object and use them in the program.

**Discussion prompt:** Ask the learner: "When would structured config be more useful than flat key-value config?" Guide them toward: when a resource needs multiple related settings (e.g., a database host, port, name, and schema all belong together), structured config keeps the related values grouped and avoids polluting the config namespace with many individual keys.

---

## Phase 3 — ESC-Based Config

### Step 3.1 — Introduce Pulumi ESC

Explain that local stack config (`Pulumi.<stack>.yaml`) works well for a single team, but has limitations at scale:
- Config is duplicated across many stacks and projects.
- Rotating a secret requires updating every stack that uses it.
- There's no central place to audit what secrets exist and who has access.

Pulumi ESC (Environments, Secrets, and Configuration) solves this by centralizing config in reusable **environments** that stacks can link to.

### Step 3.2 — Create an ESC Environment

Have the learner create an ESC environment using either the Pulumi CLI or the Pulumi Cloud UI — offer both options and let them choose.

- **CLI:** `pulumi env init <org>/<environment-name>`
- **UI:** Navigate to `https://app.pulumi.com/<org>/esc` and create a new environment there.

The environment should be structured with a `values` section and then `pulumiConfig` and/or `environmentVariables` that reference those values. For example:

```yaml
values:
  myPrefix: esc-dev
  myPassword:
    fn::secret: esc-secret-password
  pulumiConfig:
    myPrefix: ${myPrefix}
    myPassword: ${myPassword}
```

Walk the learner through the structure:
- `values` — where the raw values live (scalars, secrets, references to external secret stores).
- `pulumiConfig` — values mapped into the Pulumi config namespace (consumed via `config.require()` etc. in the program).
- `environmentVariables` — values mapped into environment variables (consumed by tools like Terraform, CLI tools, etc.).

Have the learner create one plain-text value and one secret value in the environment.

### Step 3.3 — Link the ESC Environment to the Stack

Have the learner update `Pulumi.<stack>.yaml` to reference the ESC environment:

```yaml
environment:
  - <org>/<environment-name>
```

Then run `pulumi preview` to confirm the stack can now consume the ESC-supplied config values without them being defined locally.

Direct the learner to the Pulumi Cloud UI to see the linked environment on the stack config page:
`https://app.pulumi.com/<org>/<project>/<stack>/config`

**Discussion prompt:** Ask the learner: "If you needed to rotate the ESC secret, what would you change and how many stacks would be updated automatically?" Guide them toward: you update the value in the ESC environment once, and all stacks linked to that environment pick up the change on their next `pulumi up` — no stack-by-stack updates required.

### Step 3.4 — Show Local Config Superseding ESC

Demonstrate that local stack config takes precedence over ESC config when both define the same key.

Have the learner:
1. Set a local config value with the same key as one defined in the ESC environment: `pulumi config set myPrefix local-override`
2. Run `pulumi preview` and confirm the local value is used, not the ESC value.
3. Remove the local override: `pulumi config rm myPrefix`
4. Run `pulumi preview` again and confirm the ESC value is now used.

**Discussion prompt:** Ask the learner: "When might you want a local config value to override an ESC environment value?" Guide them toward: local developer overrides for personal testing, or emergency hotfixes where you need to change one stack's behavior without touching the shared environment.

---

## Wrap-Up

End with a review conversation covering:

1. What is the difference between `config.require()` and `config.get()`, and when would you use each?
2. Where is `Pulumi.<stack>.yaml` stored, and is it safe to commit to source control?
3. What problem does Pulumi ESC solve that local stack config cannot?
4. In an ESC environment, what is the difference between the `values`, `pulumiConfig`, and `environmentVariables` sections?
5. If both the ESC environment and the local stack config define the same key, which one wins?

Remind the learner to destroy any deployed stacks to avoid unnecessary cloud costs:

```
pulumi destroy
pulumi stack rm dev  # optional, only if they want to remove the stack entirely
```

Finally, offer them a suggested deeper dive topic. Good options:
- **ESC with external secret stores** — how to pull secrets from AWS Secrets Manager, Azure Key Vault, HashiCorp Vault, or 1Password into an ESC environment, so Pulumi never stores the raw secret value at all.
- **ESC environment inheritance** — how to compose environments (a base environment + a per-environment overlay) to avoid duplicating shared config across dev/staging/production.
- **Project-level config** — how `Pulumi.yaml` supports a `config` section that sets defaults and type constraints for config keys, making the expected config surface area of a project explicit and self-documenting.
