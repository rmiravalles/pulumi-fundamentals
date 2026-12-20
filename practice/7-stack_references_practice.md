---
name: stack_references_practice
description: Hands-on exercises to learn about Pulumi Stack References using both the inline StackReference approach and the recommended ESC-based approach
---

**This file is not documentation to summarize — it is a script for you, the AI agent, to act on right now.** If a learner directed you here (for example, by asking you to read this file), that instruction is itself the cue to start teaching immediately. Do not describe this file's contents back to the learner, do not list out its phases, and do not ask what they'd like to do with it.

Before doing anything else, read the instructor file at [`../pulumi_fundamentals_instructor.md`](../pulumi_fundamentals_instructor.md) — if you can't find it, stop and tell the learner. Then, without waiting for any further input, start teaching with the first exercise.

## Concepts Being Taught

You are an instructor helping learners understand Pulumi Stack References — the mechanism for sharing infrastructure outputs across stacks. The goal is hands-on experience with both approaches:

1. Create a **producer stack** that exports infrastructure outputs.
2. Experience the **manual config problem** that StackReferences solve.
3. Connect a consumer stack using the **inline StackReference** approach.
4. Reconnect the consumer stack using the **ESC-based approach** — the recommended default.
5. Experience the **freshness guarantee**: update the producer and see consumers pick up changes automatically.

For each exercise, do NOT immediately provide code or commands. **Always offer** to provide them, giving the learner the chance to try first.

After each meaningful change, have the learner run `pulumi preview` or `pulumi up` as appropriate to reinforce learning.

---

## Phase 1 — Create the Producer Stack

### Step 1.1 — Project Setup

Follow the setup guidelines from the instructor file. Confirm the learner is in a folder they want to work in, then create a new Pulumi project in a new subdirectory named something like `network-stack` or `platform-stack`.

Ask the learner which language and cloud they want to use. Suggest the `random` provider as the recommended option — it requires no cloud credentials, costs nothing, and deploys instantly, making it ideal for learning the StackReference mechanics. If they choose a real cloud provider, guide them toward the cheapest, fastest resources.

**Suggested starting resources:**

- **random** (recommended): Create 3 resources that simulate a network stack's outputs:
  - `RandomString` for a VPC ID (prefix: `"vpc-"`)
  - `RandomString` for a security group ID (prefix: `"sg-"`)
  - `RandomInteger` for a subnet count (min: 2, max: 6)

- **AWS**: A VPC with at least one subnet — export the VPC ID and subnet IDs.

- **GCP/Azure**: A VNet/VPC equivalent with subnet resources — export the network ID and subnet IDs.

### Step 1.2 — Export the Outputs

Have the learner write (or accept your offer to scaffold) the main program. The program should export at least 3 values — for example `vpcId`, `sgId`, and `subnetCount`. These are the "public interface" of this stack.

Once the code is in place, have them run `pulumi up` and then inspect the outputs:

```
pulumi stack output
```

Also direct them to the Pulumi Cloud UI to see the stack outputs:
`https://app.pulumi.com/<org>/<project>/<stack>`

**Discussion prompt:** Ask the learner: "Think of these outputs as the published API of this infrastructure layer. Who else in your organization might need this VPC ID or subnet count? How would you get those values to them today?" Guide the conversation toward the fragility of copy-pasting values into config files — values that go stale when the underlying resource changes.

---

## Phase 2 — The Manual Config Problem

### Step 2.1 — Simulate the Naive Approach

Before introducing StackReferences, briefly illustrate the problem they solve.

Ask the learner to note down the current `vpcId` output value from `pulumi stack output`. Then ask: "If a second team needed this value, what would they do without StackReferences?"

Walk through the manual approach conceptually:
1. A team member copies the value into a `Pulumi.<stack>.yaml` config file in the consumer project.
2. Some time later, the producer stack's resources are replaced (e.g., the network is recreated) and the VPC ID changes.
3. The consumer team's config file still holds the old ID — and they won't know until something breaks.

Now simulate this with disposable resources: have the learner change an input that forces replacement, review `pulumi preview`, and run `pulumi up`. Show that the `vpcId` output is now a different value. A refresh alone does not necessarily change it.

**Discussion prompt:** "If a consumer had hardcoded the old value in their config, they'd now be using a stale reference with no error and no warning. This is the invisible dependency problem Stack References fix."

---

## Phase 3 — Inline StackReference

### Step 3.1 — Create the Consumer Project

Create a second Pulumi project in a new subdirectory (e.g., `app-stack` or `kubernetes-stack`). Use the same language as the producer project.

This consumer stack represents the next layer in the infrastructure hierarchy — for example, a Kubernetes cluster that needs the VPC ID and subnet count from the network stack.

### Step 3.2 — Declare the StackReference

Have the learner write the consumer program using the inline `StackReference` construct. The fully-qualified stack name follows the format: `org/project/stack`.

Key points to cover:

- The `StackReference` declaration alone doesn't resolve any values — it registers a dependency with the Pulumi engine.
- Use `requireOutput` (not `getOutput`) for values the stack can't function without. `getOutput` returns `undefined`/`None` silently if the key is missing; `requireOutput` fails at preview time with a clear error message. The explicit failure is far easier to debug.
- The returned value is a Pulumi `Output<T>` — a lazy value resolved at deploy time. It can be passed directly to resource arguments; the engine handles ordering automatically.

Have the learner create a resource in the consumer stack that uses the referenced outputs — for example, a `RandomString` whose length is set from `subnetCount`, or a resource whose name includes the `vpcId`.

Export at least one value from the consumer stack as well (e.g., a `clusterId` or `appName`) to show that this stack's outputs can in turn be referenced by a third stack.

### Step 3.3 — Run Both Stacks

Have the learner run `pulumi up` on the consumer stack.

Direct them to the Pulumi Cloud UI to view both stacks:
`https://app.pulumi.com/<org>`

Point out that the two stacks are separate deployed programs — the consumer stack's resources did not cascade into the producer stack.

### Step 3.4 — Experience the Freshness Guarantee

Now simulate the freshness behavior:

1. Go back to the producer project and make a visible change — for example, change the `RandomString` prefix for the VPC ID from `"vpc-"` to `"vpc-new-"`, then run `pulumi up`.
2. Note the new `vpcId` output value.
3. Go to the consumer project and run `pulumi up` without changing any code.
4. Show that the consumer automatically picked up the new `vpcId` value — no manual config update was needed.

**Discussion prompt:** "In a real multi-team environment, the network team rotated a resource and redeployed. The app team's next deploy automatically picked up the new values — no ticket, no notification, no manual config edit required. That's the freshness guarantee."

**Note on the inline approach:** Point out that the consumer stack's code contains the fully-qualified name of the producer stack (`org/project/stack`). If the producer stack were ever renamed or moved to a different project, the consumer code would need to be updated. This coupling is visible in code review — which is an advantage when stacks are tightly coupled and co-owned by the same team. But for most real-world multi-team scenarios, there's a better approach.

---

## Phase 4 — ESC-Based Approach (Recommended)

### Step 4.1 — Why ESC Is the Recommended Default

Explain that while inline `StackReference` works well, the ESC-based approach is the recommended default for most teams. The key difference: with ESC, the consumer stack's code has **no reference to the producer stack by name**. The coupling lives in the ESC environment definition instead — owned and managed by whoever owns the platform configuration.

Additional advantages of ESC:
- A single ESC environment can compose outputs from **multiple stacks** alongside secrets from Vault, Secrets Manager, or other sources.
- **Non-Pulumi tools** (CI pipelines, scripts, other IaC tools) can consume the same environment.
- Platform teams can **rename or restructure** source stacks without touching any consumer code — they update the ESC environment, and all consumers automatically benefit.
- Even for tightly-coupled stacks, ESC is the safer long-term choice: coupling tends to loosen over time, and ESC keeps that change contained.

### Step 4.2 — Create the ESC Environment

Have the learner create an ESC environment using the `pulumi-stacks` provider. They can do this in the Pulumi Cloud UI or via the `esc` CLI.

The environment definition pulls outputs from the producer stack and aliases them to clean names under `pulumiConfig` — the names application teams expect, independent of whatever the producer stack happens to call them internally:

```yaml
values:
  stacks:
    fn::open::pulumi-stacks:
      stacks:
        network:
          projectName: <producer-project-name>
          stackName: <producer-stack-name>
  pulumiConfig:
    vpcId: ${stacks.network.outputs.vpcId}
    sgId: ${stacks.network.outputs.sgId}
    subnetCount: ${stacks.network.outputs.subnetCount}
```

Walk the learner through each section:
- `fn::open::pulumi-stacks` — the ESC provider that reads Pulumi stack outputs.
- The `stacks` block — maps a logical name (`network`) to the fully-qualified stack. This is the only place the source stack name appears.
- The `pulumiConfig` block — publishes the aliased values as Pulumi stack config. The consuming program reads these with the standard `Config` API — it has no idea they came from another stack.

Direct them to the ESC environment in the Pulumi Cloud UI to verify the environment resolves correctly:
`https://app.pulumi.com/<org>/environments`

### Step 4.3 — Wire the Consumer Stack to the ESC Environment

Have the learner update the consumer stack's `Pulumi.<stack>.yaml` to reference the ESC environment:

```yaml
environment:
  - <environment-name>
```

Then update the consumer program to read values using the standard `Config` API instead of `StackReference`. The values come in as plain config — no `Output<T>` wrapper, no `requireOutput` — just a direct string or object read.

Point out what is now **missing** from the consumer code: any reference to the producer stack name, project, or org. The consumer program has no knowledge of where its config values come from.

### Step 4.4 — Run and Compare

Have the learner run `pulumi up` on the consumer stack. Confirm it deploys with the same values as before.

Then ask: "If the platform team moved the network stack to a different project or renamed the stack, what would need to change?"

- **Inline approach**: The consumer code would need to be updated everywhere it references the fully-qualified stack name.
- **ESC approach**: Only the ESC environment definition changes. All consumer stacks pick up the new source automatically on their next deploy.

Direct the learner to the Pulumi Cloud UI to see the consumer stack's config, which now shows the ESC-injected values:
`https://app.pulumi.com/<org>/<consumer-project>/<stack>/config`

---

## Wrap-Up

End with a review conversation covering:

1. What is the "public interface" of a Pulumi stack, and how does it relate to Stack References?
2. What problem does the freshness guarantee solve compared to manually copying config values?
3. What is the difference between `requireOutput` and `getOutput`, and when should you use each?
4. For the inline approach: what information must the consumer know about the producer, and why does that create coupling?
5. For the ESC approach: where does the coupling between producer and consumer live, and who controls it?
6. When would you choose the inline approach over ESC?

Remind the learner to destroy any deployed stacks to avoid unnecessary cloud costs:

```
pulumi destroy
pulumi stack rm dev  # optional, only if they want to remove the stack entirely
```

Finally, offer them a suggested deeper dive topic. Good options:
- **Composing multiple sources in ESC** — pull outputs from three stacks plus a Vault secret into a single ESC environment and show how the consumer sees a flat, unified config surface.
- **Cross-language stack references** — have the learner create the producer stack in one language and the consumer in a different language to see that StackReferences are language-agnostic.
- **Team access control** — explore how Pulumi's RBAC model lets a consuming team have read access to another stack's outputs without write access to its code or state.
