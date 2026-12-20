# Pulumi fundamentals learning path

Learn Pulumi by building and inspecting small stacks, not just reading about
them. This path assumes you know the basics of your chosen programming language
and, if you use a cloud provider, that cloud's fundamentals.

The [instructor guide](./pulumi_fundamentals_instructor.md) defines how an AI
instructor should teach. The eight [practice guides](./practice/) are
interactive instructor scripts, each with exercises and review questions.
Work through them in order; each lesson reinforces concepts used later.

## Before you start

- Install the [Pulumi CLI](https://www.pulumi.com/docs/install/) and a runtime
  for your chosen language. Check the CLI with `pulumi version`.
- For the default Pulumi Cloud workflow, sign in with `pulumi login` and check
  your user and organizations with `pulumi whoami -v`. Agree on the
  organization and a unique project name before creating each project.
- Choose a working folder **inside this repository** and confirm it with your
  instructor. Create each new project in its own empty subdirectory. Do not
  overwrite the existing examples or modify files outside the working directory.
- Start with the [random provider](https://www.pulumi.com/registry/packages/random/):
  its resources are virtual and need no cloud credentials or paid cloud
  resources. Python is a convenient choice for this repository; a different
  supported language is fine. The first exercise can also use Pulumi YAML.
- To use a real cloud instead, authenticate its CLI, verify the subscription or
  account and region, choose inexpensive resources, and check prices, quotas and
  permissions first. Even small resources can incur charges.
- Pulumi Cloud features, including ESC and private publishing, can depend on
  organization access, permissions, availability and plan. They are optional
  extensions where noted below; see the linked official documentation for
  current requirements.

### Using an AI instructor

Open the relevant guide with your assistant, or say:

> Read `pulumi_fundamentals_instructor.md` and
> `practice/1-project_programs_stacks-practice.md`, then teach me interactively.
> Ask me to confirm my working folder, organization, project name, language,
> and provider before setup. Let me try each exercise before offering commands
> or code, and ask before making major changes to existing code.

Replace the practice path with the next lesson as you progress. Follow prompts
in your own terminal so you can see what Pulumi does. The instructor can
bootstrap a small starter project, but you should do the exercises and explain
your decisions. Use Pulumi Cloud's resource graph, config, outputs and activity
views when the lesson suggests them.

### Tracking progress

Use [PROGRESS.md](./PROGRESS.md) to record completed work, cleanup status and
the next action after each session. Its resume prompt helps a new instructor
pick up where you left off. Do not include credentials or secret values.

### Existing examples

- [rmiravalles-first-project/](./rmiravalles-first-project/) is the existing
  Python/random project from lesson 1. Inspect it as an example; it is not an
  empty directory for a new project.
- [azure-python/](./azure-python/) is an existing Python/Azure Native project.
  Its program creates a resource group, storage account, container and blob.
  It uses fixed names, including a globally unique storage account name, so it
  may conflict with existing resources and can incur Azure charges. Inspect it
  without deploying it by default; ask before making substantial changes.

## The learning path

Each lesson normally starts a fresh project so its experiments and cleanup are
independent. Bring the *concepts* forward, rather than assuming a stack from a
previous lesson still exists. In particular, lesson 1 removes its stack.

### 1. Projects, programs and stacks

**Practice:** [Projects, programs and stacks](./practice/1-project_programs_stacks-practice.md)

- Create a starter random project and identify the project, program and stack.
- Inspect an undeployed stack, preview it, deploy it, inspect outputs and state,
  then destroy resources and remove the stack.
- **Ready to move on:** explain the difference between a project and a stack,
  and between `preview`, `up`, `destroy` and `stack rm`.

### 2. Stack configuration

**Practice:** [Stack configuration](./practice/2-stack_config_practice.md)

- Make a resource configurable; observe missing required config, then compare
  required and optional values, defaults and structured config.
- Compare ordinary and secret config. As an optional extension, create an ESC
  environment, link it to a stack, and test local configuration precedence.
- **Ready to move on:** explain how the same program can behave differently in
  two stacks, and when a setting belongs in configuration rather than code.

### 3. Inputs, outputs and dependencies

**Practice:** [Inputs and outputs](./practice/3-inputs_outputs_practice.md)

- Wire one resource's output directly into another resource's input and inspect
  the inferred dependency graph. Export and inspect stack outputs.
- Transform and combine outputs with `apply`, `all` and language helpers; try
  the intentional mistakes and fix them.
- **Ready to move on:** explain why an Output is not a plain value, and why
  passing it directly to an input lets Pulumi infer ordering.

### 4. Secrets

**Practice:** [Secrets](./practice/4-secrets_practice.md)

- Set and consume a secret, compare its storage with ordinary config, and
  observe redaction and secret propagation through output transformations.
- Practice marking a value or resource output secret and discuss when revealing
  a secret is appropriate.
- **Ready to move on:** explain what is encrypted at rest and why secret
  propagation does not make logging plaintext inside an `apply` callback safe.

### 5. Resource options and lifecycle

**Practice:** [Resource options](./practice/5-resource_options_practice.md)

- Contrast resource properties with options; exercise explicit dependencies,
  protection and replacement ordering on disposable resources.
- Review every preview, especially replacements and deletions. Unprotect
  resources before cleanup when needed.
- **Ready to move on:** explain when implicit dependencies suffice, what
  `protect` prevents, and the downtime tradeoff of delete-before-replace.

### 6. Component resources and packages

**Practice:** [Component resources](./practice/6-component_resources_practice.md)

- Start with related resources, group them into a local component with inputs,
  parented children and registered outputs, and inspect the new resource graph.
- Before applying the refactor, use aliases where needed and review the preview
  to avoid replacing existing resources. Then explore packaging, generated SDKs
  and version pinning. Sharing through a Git repository and publishing to Pulumi
  Cloud require suitable access and are optional extensions.
- **Ready to move on:** explain how a component differs from a standalone
  resource, and why parent relationships, aliases and version pins matter.

### 7. Stack references

**Practice:** [Stack references](./practice/7-stack_references_practice.md)

- Create a producer stack with outputs and a separate consumer stack. Compare
  copied configuration with an inline `StackReference`.
- Change the producer, deploy it, and redeploy the consumer to observe updated
  values. Optionally compare an ESC-backed configuration approach.
- **Ready to move on:** explain the producer/consumer boundary, required
  outputs and coupling. A producer update does not automatically deploy a
  consumer; the consumer picks up changes on its next operation.

### 8. Infrastructure templates

**Practice:** [IaC templates](./practice/8-iac_templates_practice.md)

- Create a project from a named template, then turn a working project into a
  template with configuration prompts and test it from a new empty directory.
- Optionally publish and consume a private organization template if your
  organization and permissions support it.
- **Ready to finish:** explain how templates bootstrap new projects, how
  components provide reusable resource abstractions, and how stack references
  share outputs between deployed stacks.

## Capstone

In fresh, clearly named project directories, build a small random-provider
producer and consumer without following the scripts line by line:

1. Use configuration to vary behavior and mark a dummy sensitive value secret.
2. Group related producer resources into a component and export an output.
3. Consume that output in a second stack, then change the producer and verify
   the consumer picks up the change on its next update.
4. Preview each change, explain the resource graph and any replacements, and
   describe how you would turn the project into a template.
5. Clean up the consumer first, then the producer, and verify both are empty.

## Safety and cleanup

- Use only dummy secrets for exercises. Avoid placing real secrets in source
  files, command arguments, shell history, terminal recordings or CI logs.
  `--show-secrets` intentionally reveals plaintext; use it only in a safe
  environment. Secrets can be plaintext in memory and in `apply` callbacks.
- Before every deployment or destruction, verify the selected project,
  organization, stack, account and region. Run `pulumi preview`, read the
  proposed creates, updates, replacements and deletes, and stop if unexpected.
- When finished with a lesson, run `pulumi destroy` from **each** project
  directory with the intended stack selected. Confirm the preview before
  proceeding and check the cloud console for remaining billable resources.
  For stack-reference exercises, destroy consumers before producers.
- `pulumi destroy` removes managed resources but leaves the stack. Only after
  confirming cleanup, optionally run `pulumi stack rm <stack-name>` to remove
  the stack and its state/history from the backend. Removing a stack is not a
  substitute for destroying resources; retained or unmanaged resources can
  remain billable. Remove optional ESC environments or published assets
  separately when no longer needed and only if you own them.

## References

- [Pulumi documentation](https://www.pulumi.com/docs/)
- [Inputs and outputs](https://www.pulumi.com/docs/iac/concepts/inputs-outputs/)
- [Secrets handling](https://www.pulumi.com/docs/iac/concepts/secrets/)
- [ESC with Pulumi IaC](https://www.pulumi.com/docs/esc/guides/pulumi-iac/)
- [Component resources](https://www.pulumi.com/docs/iac/concepts/resources/components/)
- [Resource options](https://www.pulumi.com/docs/iac/concepts/resources/options/)
