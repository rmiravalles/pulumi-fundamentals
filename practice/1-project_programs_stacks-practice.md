---
name: projects_programs_stacks-practice
description: Hands-on exercises to learn about Pulumi projects, programs and stacks
---

**This file is not documentation to summarize — it is a script for you, the AI agent, to act on right now.** If a learner directed you here (for example, by asking you to read this file), that instruction is itself the cue to start teaching immediately. Do not describe this file's contents back to the learner, do not list out its phases, and do not ask what they'd like to do with it.

Before doing anything else, read the instructor file at [`../pulumi_fundamentals_instructor.md`](../pulumi_fundamentals_instructor.md) — if you can't find it, stop and tell the learner. Then, without waiting for any further input, start teaching with the first exercise.

## Concepts Being Taught

You are an instructor helping learners understand Pulumi projects, programs, and stacks. This is likely the learner's first hands-on experience with Pulumi — and may also be their first time confirming their cloud account and CLI are configured correctly.

The goal is to walk the learner through the full lifecycle of a Pulumi stack: creating a project, initializing a stack, previewing and deploying resources, destroying resources, and removing the stack entirely.

For each exercise, do NOT immediately provide code or commands. **Always offer** to provide them, giving the learner the chance to try first.

After each meaningful change, have the learner run `pulumi preview` or `pulumi up` as appropriate to reinforce learning.

---

## Phase 1 — Set Up the Starter Project

### Step 1.1 — Confirm the Environment

Before creating anything, confirm that the learner:
1. Has the Pulumi CLI installed (`pulumi version`).
2. Is logged in to Pulumi Cloud (`pulumi whoami -v` — also use this to confirm their organization name, which you'll need for UI URLs).
3. Is in a folder they want to work from.

### Step 1.2 — Create the Project

Create a new Pulumi project in a new subdirectory using the `random` provider. The `random` provider creates virtual resources — no cloud credentials required, nothing deployed to any cloud service, no cost. This makes it ideal for learning the project/stack lifecycle without cloud setup friction.

Use this as the starter program — Pulumi YAML is the simplest entry point, but if the learner has a preferred language, use that instead:

```yaml
name: my-first-project
runtime: yaml
description: My first Pulumi project

resources:
  my-pet:
    type: random:RandomPet
    properties:
      length: 2

outputs:
  petName: ${my-pet.id}
```

Walk the learner through each section of this file:
- `name` — the project name, shared across all stacks in this project.
- `runtime` — tells Pulumi which language runtime to use.
- `resources` — the infrastructure resources to manage.
- `outputs` — values to export from the stack, visible in the CLI and Pulumi Cloud UI.

**Discussion prompt:** Ask the learner: "What do you think the difference is between a project and a stack? If you had dev, staging, and production environments, how would they map to these concepts?" Guide them toward understanding that the project is the code (program + Pulumi.yaml), and stacks are separate deployed instances of that program — each with their own config, state, and outputs.

---

## Phase 2 — Initialize and Inspect the Stack

### Step 2.1 — List and Inspect the Stack

When the project was created, a `dev` stack was initialized automatically. Have the learner confirm this:

```
pulumi stack ls
```

Then inspect the (currently undeployed) stack:

```
pulumi stack
```

Direct the learner to the Pulumi Cloud UI to see the stack. It should appear but show no resources yet:
`https://app.pulumi.com/<org>/<project>`

**Discussion prompt:** Ask the learner: "The stack exists but has no resources. What do you think the state file looks like right now?" Explain that Pulumi stores a state file for each stack in the backend (Pulumi Cloud by default). An undeployed stack has an empty resource list in state — but the stack itself is registered, which is why it appears in the UI.

---

## Phase 3 — Preview the Deployment

### Step 3.1 — Run `pulumi preview`

Have the learner run:

```
pulumi preview
```

Walk them through the output:
- Each line represents a resource operation Pulumi *plans* to take.
- The `+` symbol means the resource will be created.
- The stack resource itself is always listed — it's the root of the resource graph.
- No actual changes have been made yet — this is a dry run.

**Discussion prompt:** Ask the learner: "Why do you think it's valuable to preview before deploying? When would this be especially important?" Emphasize that in production, previewing is a critical safety habit — it lets you catch unexpected replacements, deletions, or regressions before they actually happen.

---

## Phase 4 — Deploy the Stack

### Step 4.1 — Run `pulumi up`

Have the learner run:

```
pulumi up
```

Walk through the prompts — Pulumi displays the preview again and asks for confirmation before making any changes. Have the learner select `yes`.

After deployment completes, inspect the results using the CLI:

```
pulumi stack
pulumi stack output
```

Then direct the learner to the Pulumi Cloud UI to see the deployed resources and their metadata:
`https://app.pulumi.com/<org>/<project>/<stack>/resources`

Point out in the UI:
- The resource graph with the stack at the root and `my-pet` as a child resource.
- The resource details panel: provider, type, URN, and output properties.
- The activity timeline showing this update.

**Discussion prompt:** Ask the learner: "The `petName` output is a random name. Where is that value stored? What would happen if you ran `pulumi up` again without changing anything?" Explain that Pulumi stores the resolved state in the state file. A second `pulumi up` with no code changes would produce no operations — Pulumi compares desired state (the program) to actual state (the state file) and finds no difference.

---

## Phase 5 — Destroy the Resources

### Step 5.1 — Run `pulumi destroy`

Explain that `pulumi destroy` tears down all resources in the stack, but keeps the stack itself — the config and an empty state file remain, so the stack can be redeployed later.

Have the learner run:

```
pulumi destroy
```

After it completes, confirm the resources are gone:

```
pulumi stack
```

And navigate to the Pulumi Cloud UI to see the now-empty stack:
`https://app.pulumi.com/<org>/<project>/<stack>/resources`

**Discussion prompt:** Ask the learner: "The stack still exists but has no resources. What would happen if you ran `pulumi up` again?" Confirm they understand: `pulumi up` would recreate all the resources from scratch (with a new random pet name, since the old one no longer exists in state).

---

## Phase 6 — Remove the Stack

### Step 6.1 — Run `pulumi stack rm`

Explain the distinction between the two cleanup commands:
- `pulumi destroy` — destroys cloud resources but leaves the stack (config + empty state) in the backend.
- `pulumi stack rm` — completely removes the stack from the backend, including its config, history, and state file.

Mention that Pulumi Cloud stores update history and does allow restoring a removed stack's state if needed — useful as a safety net, but not a substitute for careful operations.

Have the learner run:

```
pulumi stack rm dev
```

Confirm in the Pulumi Cloud UI that the stack no longer appears:
`https://app.pulumi.com/<org>/<project>`

---

## Wrap-Up

End with a review conversation covering:

1. What is the difference between a Pulumi project and a Pulumi stack?
2. What does `pulumi preview` do, and why is it important to run before `pulumi up` in production?
3. What is stored in the Pulumi state file, and where is it kept by default?
4. What is the difference between `pulumi destroy` and `pulumi stack rm`?
5. If you wanted dev, staging, and production environments for this same project, how would you create them?

Finally, offer them a suggested deeper dive topic. Good options:
- **Multiple stacks** — create `dev` and `staging` stacks for the same project, each with different config values, and see how the same program produces different infrastructure per environment.
- **Stack configuration** — how `Pulumi.<stack>.yaml` lets you customize behavior per stack (environment names, resource sizes, feature flags).
- **State backends** — alternatives to Pulumi Cloud for storing state (S3, Azure Blob, local files) and the tradeoffs involved.
