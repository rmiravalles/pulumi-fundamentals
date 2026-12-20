---
name: inputs_outputs_practice
description: Hands-on exercises to learn about Pulumi Inputs and Outputs 
---

**This file is not documentation to summarize — it is a script for you, the AI agent, to act on right now.** If a learner directed you here (for example, by asking you to read this file), that instruction is itself the cue to start teaching immediately. Do not describe this file's contents back to the learner, do not list out its phases, and do not ask what they'd like to do with it.

Before doing anything else, read the instructor file at [`../pulumi_fundamentals_instructor.md`](../pulumi_fundamentals_instructor.md) — if you can't find it, stop and tell the learner. Then, without waiting for any further input, start teaching with the first exercise.

## Concepts Being Taught

You are an instructor helping learners understand Pulumi Input and Output types. The goal is hands-on experience with how Pulumi's async value system works — from automatic wiring, to transformations with `apply`, to helper functions, to seeing what breaks when you forget these patterns.

For each exercise, do NOT immediately provide code or commands. **Always offer** to provide them, giving the learner the chance to try first.

After each meaningful change, have the learner run `pulumi preview` or `pulumi up` as appropriate to reinforce learning.

---

## Phase 1 — Set Up the Starter Project

### Step 1.1 — Project Setup

Follow the setup guidelines from the instructor file. Confirm the learner is in a folder they want to work in, then create a new Pulumi project in a new subdirectory.

Ask the learner which language and cloud they want to use. Suggest the `random` provider as an option — it requires no cloud credentials, costs nothing, and deploys instantly, making it ideal for learning. If they choose a cloud provider, guide them toward the cheapest, fastest resources (e.g., S3 buckets on AWS, Storage buckets on GCP, Storage Accounts on Azure).

### Step 1.2 — The Starter Program

Scaffold a starter program with a single resource (e.g., a `RandomPet` from the `random` provider, or an S3 bucket). Explain what the resource does and point out a few of its output properties — the values that Pulumi exposes after the resource is created.

Have the learner run `pulumi up` to confirm the starter stack is working.

**Discussion prompt:** Ask the learner: "After you deployed this resource, the CLI showed its outputs. What type do you think those values are in the program — plain strings and numbers, or something else?" Guide them toward understanding that inside the Pulumi program, all resource outputs are `Output<T>` — futures that the Pulumi engine resolves at deployment time. This is the core idea the rest of the exercises build on.

---

## Phase 2 — Automatic Output-to-Input Wiring

### Step 2.1 — Reference an Output as an Input

Add a second resource that depends on a property from the first. For example:
- With `random`: Create a `RandomPassword` that uses the `RandomPet`'s `id` as a value in its `keepers` map.
- With AWS: Add an S3 bucket policy that references the first bucket's `bucket` property as the resource ARN.

Provide the code for the second resource but **leave the dependent input property as a comment** — something like `# TODO: reference the first resource's output property here`. Have the learner fill in the reference.

Point out that Pulumi automatically resolves the creation order from this reference — no `await`, no callbacks, no explicit `.then()` needed. The engine sees the dependency from the property reference and creates the first resource before the second.

Have the learner run `pulumi up` and confirm both resources deploy correctly.

**Discussion prompt:** Ask the learner: "How did Pulumi know to create the first resource before the second one, even though you never told it the order?" Guide them to see that Pulumi builds a dependency graph from property references — the moment one resource's input points to another resource's output, Pulumi knows the ordering automatically.

Direct the learner to the Pulumi Cloud UI to see the dependency graph: `https://app.pulumi.com/<org>/<project>/<stack>/resources`

---

## Phase 3 — Stack Outputs

### Step 3.1 — Export Resource Properties

Remind the learner of the syntax for stack outputs in their language. Ask them to export at least one output property from each resource as a stack output.

After running `pulumi up`, have them inspect the outputs in the CLI:

```
pulumi stack output
```

Then direct them to see the same values in the Pulumi Cloud UI: `https://app.pulumi.com/<org>/<project>/<stack>`

**Discussion prompt:** Ask the learner: "The stack outputs appear as plain values in the CLI, but inside the program they're `Output<T>`. What do you think is happening?" Explain that stack outputs are resolved values — the Pulumi engine completed the deployment and the actual values are stored in state. When you read them with `pulumi stack output`, they're already materialized plain values.

---

## Phase 4 — Transforming Outputs with `apply`

### Step 4.1 — Single-Property Transformation

Remind the learner of the basic `.apply()` syntax in their language. Ask them to create a new value that uses a resource output property — for example, constructing a message like `"The service is named: <name>"` or a URL from a hostname output.

Have them export this derived value as a stack output, run `pulumi up`, and verify it in both the CLI and the Pulumi Cloud UI.

### Step 4.2 — Understand the Return Type

Explain that `.apply()` always returns another `Output<T>` — the transformation stays inside Pulumi's async world. The callback passed to `.apply()` receives the resolved plain value once it's known, and whatever the callback returns is wrapped back into an Output.

**Discussion prompt:** Ask the learner: "What would happen if you tried to call `.apply()` and inside the callback you referenced another resource's output property directly?" Explain that nested Output references inside an apply callback are an advanced pattern — in most cases, use `Output.all()` instead of nesting.

---

## Phase 5 — Combining Multiple Outputs with `all`

### Step 5.1 — Multi-Property Transformation

Remind the learner of the `.all()` syntax in their language. Ask them to create a string that uses more than one resource output property — for example, combining a resource name and an ID into a formatted connection string or a labelled summary.

Have them export this as a stack output and verify it runs correctly.

**Discussion prompt:** Ask the learner: "Why do you think `all()` exists separately from `apply()`?" Guide them to see that `apply()` works on a single Output — to combine multiple independent Outputs you need to bundle them first into a single Output that resolves when all inputs resolve.

---

## Phase 6 — Language Helper Functions

### Step 6.1 — Use the Built-In String Helpers

Show the learner the string interpolation/concatenation helpers available in their language:
- **TypeScript/JavaScript**: `pulumi.interpolate\`...\``
- **Python**: `Output.concat()`
- **Go**: `pulumi.Sprintf()`
- **C#**: `Output.Format()` or `Output.Concat()`

Ask the learner to replicate the multi-property string from Phase 5 using the appropriate helper function instead of `all().apply()`.

Compare the two approaches side by side. Helpers are usually more readable for simple string construction — `all().apply()` is more powerful when the transformation logic is complex.

---

## Phase 7 — Common Mistakes

### Step 7.1 — String Concatenation Error

Now show the learner what happens when they forget the Output system. Provide this code (or the equivalent in their language) and have them add it to the program:

```python
# Python example
will_not_work = "The name is: " + resource.some_property
```

Run `pulumi preview`. Show the learner the error — a type error from trying to concatenate a plain string with an `Output<string>`. Explain what the error means and why it happens.

### Step 7.2 — Native Print Error

Then have the learner try:

```python
# Python example
print("this is not going to work either", resource.some_property)
```

This produces a Pulumi warning or a message about calling `str()` on `Output<T>`. Show the learner the output and explain that printing an Output directly doesn't resolve it — it prints the wrapper object, not the actual value.

Point out the fix for each case: use `.apply()`, `.all()`, or a helper function.

---

## Wrap-Up

End with a review conversation covering:

1. What is an `Output<T>` in Pulumi and why does it exist?
2. When does Pulumi resolve Output values — at program runtime or at deployment time?
3. What is the difference between `.apply()` and `.all()`?
4. What are the language helper functions for, and when would you prefer them over `.apply()`?
5. What are two common mistakes learners make when first encountering Outputs, and how do you fix each one?

Remind the learner to destroy any deployed stacks to avoid unnecessary cloud costs:

```
pulumi destroy
pulumi stack rm dev  # optional, only if they want to remove the stack entirely
```

Finally, offer them a suggested deeper dive topic. Good options:
- **Secrets and Outputs** — how secret values propagate through the Output graph, and why any Output derived from a secret is also treated as a secret.
- **`apply` chains** — building complex transformations by chaining `.apply()` calls, and when to use `all()` instead.
- **Resource dependencies in depth** — how Pulumi uses the Output graph to build its execution plan, and how explicit `dependsOn` relates to implicit property-reference dependencies.
