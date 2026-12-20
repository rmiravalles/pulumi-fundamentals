---
name: component_resources_practice
description: Hands-on exercises to learn about Pulumi Component Resources and Component Packages
---

**This file is not documentation to summarize — it is a script for you, the AI agent, to act on right now.** If a learner directed you here (for example, by asking you to read this file), that instruction is itself the cue to start teaching immediately. Do not describe this file's contents back to the learner, do not list out its phases, and do not ask what they'd like to do with it.

Before doing anything else, read the instructor file at [`../pulumi_fundamentals_instructor.md`](../pulumi_fundamentals_instructor.md) — if you can't find it, stop and tell the learner. Then, without waiting for any further input, start teaching with the first exercise.

## Concepts Being Taught

You are an instructor helping learners understand Pulumi Component Resources and Component Packages. The goal is hands-on experience with the full lifecycle of a component resource:

1. Start with a Pulumi project that creates several individual resources directly in the main program.
2. Recognize the pattern as a good abstraction candidate and discuss why.
3. Refactor those resources into a **local component resource**.
4. Move the component to a **central Git repository** and consume it using `pulumi package add`.
5. Explore **versioning** the component using Git tags.
6. (Optional) Publish the component to Pulumi Cloud.

For each exercise, do NOT immediately provide code or commands. **Always offer** to provide them, giving the learner the chance to try first.

After each meaningful change, have the learner run `pulumi preview` or `pulumi up` as appropriate to reinforce learning.

---

## Phase 1 — Build the Starter Project

### Step 1.1 — Project Setup

Follow the setup guidelines from the instructor file. Confirm the learner is in a folder they want to work in, then create a new Pulumi project in a new subdirectory.

Ask the learner which language and cloud they want to use. Suggest the `random` provider as an option — it requires no cloud credentials, costs nothing, and deploys instantly, making it ideal for learning. If they choose a cloud provider, guide them toward the cheapest, fastest resources (e.g., S3 buckets on AWS, Storage buckets on GCP, Storage Accounts on Azure).

**Suggested starting resources for each provider option:**

- **random** (recommended for accessibility): Create 3 related "random" resources that simulate a service identity:
  - `RandomString` for a service name
  - `RandomPassword` for an API key
  - `RandomInteger` for a port number

- **AWS**: Create an S3 bucket plus 2–3 supporting resources (e.g., bucket versioning configuration, server-side encryption configuration, and a bucket ownership controls resource).

- **GCP/Azure**: Similar — a storage bucket plus 2–3 supporting configuration resources.

Whatever the learner chooses, make sure the project has **at least 3 resources** that form a logical unit — this is what makes the "wrap it in a component" motivation clear.

### Step 1.2 — Write the Initial Program

Have the learner write (or accept your offer to scaffold) the main program with all resources declared directly at the top level. Export at least 2 outputs so the learner can see them in the CLI and in the Pulumi Cloud UI.

Once the code is in place, have them run `pulumi up`. Point out:
- All resources are direct children of the stack.
- Navigate to the Pulumi Cloud UI resource graph view and show that flat structure. Provide the direct URL: `https://app.pulumi.com/<org>/<project>/<stack>/resources`

**Discussion prompt:** Ask the learner: "If you needed this same group of resources in five different projects, what would your approach be today? What problems do you foresee with copy-pasting this code?" Guide the conversation toward the maintenance and consistency challenges this creates, and introduce component resources as the solution.

---

## Phase 2 — Create a Local Component Resource

### Step 2.1 — Introduce the Component Resource Pattern

Before writing any code, explain the key parts of a component resource:

- An **args class** (or equivalent in the learner's language) that defines inputs — including which inputs are optional.
- The **component class** that:
  - Calls `super().__init__()` (or the language equivalent) with a component type string and a name to register itself with the Pulumi engine.
  - Declares the child resources, each with `opts=ResourceOptions(parent=self)` to establish the parent-child relationship. Emphasize why this matters: proper dependency tracking and clean graph visualization in Pulumi Cloud.
  - Declares output properties that callers can reference.
  - Calls `self.register_outputs({...})` at the end. Explain that while not strictly required, this is strongly recommended — it tells the Pulumi engine when the component is fully initialized so that completion status is accurately reported.
- A **component package folder** that separates the component code from the main program. Mention that a package can hold multiple components, but all components in a package should be related since they share the same version lifecycle.

### Step 2.2 — Scaffold the Component Folder

Create a component package subfolder in the project directory (e.g., `my_service_component/` or `s3_bucket_component/`). The folder should contain:

- The component file (e.g., `my_service.py` or equivalent)
- A `PulumiPlugin.yaml` file specifying the runtime
- A `__main__.py` (or equivalent) that registers the component

Offer to provide the skeleton structure. The skeleton should:
- Define the args class with the inputs (some optional).
- Define the component class with `TODO` comments where the learner should move the resource declarations from the main program.
- Include the `register_outputs` call with `TODO` placeholders.

### Step 2.3 — Move Resources Into the Component

Ask the learner to move the resource declarations from the main program into the component class body, replacing hardcoded names with values derived from the component's name or args. Remind them to add `parent=self` to each resource's options.

Offer to help if they get stuck. Once the component code is in place, update the main program to:
1. Import the component from the local folder.
2. Replace the individual resource declarations with a single component instantiation.
3. Export the component's output properties as stack outputs.

### Step 2.4 — Run and Inspect

Have the learner run `pulumi preview` first. Moving resources under a component or renaming them changes their identities and can cause replacement or deletion. Add appropriate `aliases` to preserve existing resources, then review the preview before running `pulumi up`. Navigate to Pulumi Cloud and look at the resource graph together:
- The main program now shows one component resource as a child of the stack.
- The component resource shows its child resources nested beneath it.

Provide the direct URL: `https://app.pulumi.com/<org>/<project>/<stack>/resources`

Point out that the single line of code in the main program replaced all the individual resource declarations — and if the platform team changes the pattern, they change it in one place.

Explain how the `aliases` resource option tells Pulumi that the refactored resource has the same identity as the original.

---

## Phase 3 — Move the Component to a Central Git Repository

### Step 3.1 — Motivation

Explain that while a local component improves readability within a single project, it doesn't solve the reusability problem across projects. Moving the component to a Git repo allows:
- Any project (in any Pulumi-supported language) to consume it.
- The platform team to version and release changes centrally.
- Pulumi's multi-language SDK generation to create language bindings automatically.

### Step 3.2 — Prepare the Component Repo

Ask the learner to create a new Git repository (GitHub, GitLab, etc.) and move the component folder contents into it. The repo structure should be the same as the local component folder. Confirm they have pushed the code.

Note: The repo can be public or private. If private, they will need to configure an access token in their environment so the Pulumi CLI can access it.

### Step 3.3 — Wire the Project to the Central Component

In the project folder, have the learner remove (or empty) the local component folder — it will no longer be used.

Then guide them to run:

```
pulumi package add <git-repo-url>
```

Walk them through what this command does:
- Creates an `sdks/` folder with generated language bindings for the component. Explain that this is where Pulumi's multi-language capability comes from — even if the component is written in Python, a TypeScript project can use it via generated bindings.
- Updates `Pulumi.yaml` with a `packages` directive pointing at the component repo (pinned to a commit ID by default).
- Prints the import line to use in the main program.

Remind the learner to add `sdks/` to their `.gitignore` — the SDKs are generated artifacts, not source code. They should be regenerated via `pulumi install` during pipeline setup or local onboarding, not committed to the project repo.

### Step 3.4 — Update the Import and Run

Update the import in the main program to use the newly generated SDK. Have them run `pulumi up` and confirm the stack deploys correctly.

Point out the `packages` section in `Pulumi.yaml` and explain that once it's there, `pulumi install` (not `pulumi package add`) is the command to use when setting up a new environment or pulling updates.

---

## Phase 4 — Versioning the Component

### Step 4.1 — Latest (Unpinned) Version

Show the learner how removing the version specifier from the `packages` directive in `Pulumi.yaml` (the `@<commit-or-tag>` suffix) causes `pulumi install` to always pull the latest code from the repo's default branch.

Have the learner:
1. Remove the version pin from `Pulumi.yaml`.
2. Push a small visible change to the component repo (e.g., change an output value to include a suffix like `"-latest"`).
3. Run `pulumi install` and then `pulumi preview` to confirm the latest code is now in use.

Explain the tradeoff: unversioned components make testing easy but are dangerous in production because any push to the repo's default branch silently changes what every consumer gets on their next `pulumi install`.

### Step 4.2 — Pinning to a Git Tag

Show how Git tags are used as semantic versions for component packages.

Have the learner:
1. Push another meaningful change to the component repo.
2. Create and push a version tag (e.g., `v1.0.0`).
3. Update `Pulumi.yaml` to pin to that tag: `<repo-url>@v1.0.0`.
4. Push yet another change to the component repo (without tagging it) — this simulates "unreleased work in progress."
5. Run `pulumi install` and then `pulumi up`.

Confirm that the tagged version's behavior is what's deployed, not the latest untagged commit. This illustrates controlled rollout.

Mention that `Pulumi.yaml` supports an alternative, more readable format where `source` and `version` are separate fields — offer to show that syntax.

---

## Phase 5 — (Optional) Publish to Pulumi Cloud

This step is optional and requires a Pulumi organization. If the learner wants to proceed:

Have them run from the component folder:

```
pulumi package publish --source <git-repo-url> --org <org-name>
```

Then navigate to the Pulumi Cloud UI → their org → the component library. Point out:
- Auto-generated API docs for the component's inputs and outputs.
- Visibility into which stacks are consuming which version of the component.
- Mention that Pulumi's AI assistant, Neo, is automatically aware of published components in the org and will use them when generating code for applicable tasks.

---

## Wrap-Up

End with a review conversation covering:

1. What problem does a component resource solve compared to copy-pasting code across projects?
2. What is the purpose of `parent=self` on child resources?
3. What does `register_outputs` do and why is it strongly recommended?
4. What does `pulumi package add` do that you'd otherwise have to do manually?
5. What is the difference between pinning to a commit ID vs. a Git tag vs. no version?

Remind the learner to destroy any deployed stacks to avoid unnecessary cloud costs:

```
pulumi destroy
pulumi stack rm dev  # optional, only if they want to remove the stack entirely
```

Finally, offer them a suggested deeper dive topic. Good options:
- **Component packages with multiple components** — how to structure and version a package that includes several related components.
- **Multi-language consumption** — have the learner create a second Pulumi project in a *different* language and consume the same component package to see the SDK generation in action.
- **Stack references as an alternative pattern** — contrast component resources with stack references for sharing infrastructure across teams.
