# Learning progress

Update this file after each learning session. Record the current lesson and
exercise, what was practiced, any remaining resources and the next action.
For every lesson, include a "Pulumi CLI commands practiced" list containing the
meaningful commands used during that session, with example values where useful
and no credentials or secret values.
Do not record credentials, tokens, secret values or sensitive output.

## Resume here

- **Next:** [Lesson 3: Inputs and outputs](./practice/3-inputs_outputs_practice.md),
  beginning with project setup.
- **Starting point:** Confirm the working folder and organization again, then
  create a new project in an empty subdirectory. Do not assume the previous
  stack still exists.
- **Preferences:** Python and the random provider; interactive instruction.
  Let the learner try each command before offering it or a hint.

To resume in a new session, ask:

> Read `PROGRESS.md` and `pulumi_fundamentals_instructor.md`, then resume the
> learning path from the recorded next action. Update the progress log when we
> finish.

## Lesson checklist

- [x] [1. Projects, programs and stacks](./practice/1-project_programs_stacks-practice.md)
- [x] [2. Stack configuration](./practice/2-stack_config_practice.md)
- [ ] [3. Inputs and outputs](./practice/3-inputs_outputs_practice.md)
- [ ] [4. Secrets](./practice/4-secrets_practice.md)
- [ ] [5. Resource options](./practice/5-resource_options_practice.md)
- [ ] [6. Component resources](./practice/6-component_resources_practice.md)
- [ ] [7. Stack references](./practice/7-stack_references_practice.md)
- [ ] [8. IaC templates](./practice/8-iac_templates_practice.md)
- [ ] [Capstone](./README.md#capstone)

## Session log

### 2026-12-20 — Projects, programs and stacks

- Completed lesson 1 using Python and the random provider in
  [rmiravalles-first-project/](./rmiravalles-first-project/).
- Created and inspected the `dev` stack, previewed and deployed the program,
  inspected its output, and confirmed a repeat update reported two unchanged
  resources.
- Destroyed the resources and removed the stack. The learner confirmed that
  no stacks appeared afterward; the project files remain.
- Reviewed how separate stacks share a program but maintain separate state,
  configuration and outputs.
- **Pulumi CLI commands practiced:**
  - `pulumi version`
  - `pulumi whoami -v`
  - `pulumi new random-python`
  - `pulumi stack ls`
  - `pulumi stack`
  - `pulumi preview`
  - `pulumi up`
  - `pulumi stack output`
  - `pulumi destroy`
  - `pulumi stack rm dev`
- **Next:** Start lesson 2 with a fresh project.

### 2026-12-22 — Stack configuration

- Completed lesson 2 using Python and the random provider in
  [rmiravalles-stack-config/](./rmiravalles-stack-config/).
- Practiced required and defaulted config reads, plain-text and secret stack
  config, structured config objects, ESC environments, ESC-to-stack linking,
  and local-over-ESC precedence.
- Created an ESC environment and confirmed `esc-dev` was consumed when no local
  prefix remained. Confirmed `local-override` took precedence while present,
  then confirmed ESC was used again after removing the local value.
- Destroyed the RandomPet resources and removed the `dev` stack; no stacks
  remain for this project, and the project files remain.
- **Pulumi CLI commands practiced:**
  - `pulumi new random-python --name rmiravalles-stack-config`
  - `pulumi whoami -v`
  - `pulumi preview`
  - `pulumi up`
  - `pulumi config set myPrefix dev`
  - `pulumi config rm myPrefix`
  - `pulumi config set --secret myPassword <value>`
  - `pulumi stack output`
  - `pulumi config set --path myService.name my-app`
  - `pulumi config set --path myService.port 8080`
  - `pulumi config get myService`
  - `pulumi env ls`
  - `pulumi env init rmiravalles-stack-config/stack-config-dev`
  - `pulumi env edit rmiravalles-stack-config/stack-config-dev`
  - `pulumi env open rmiravalles-stack-config/stack-config-dev`
  - `pulumi config set myPrefix local-override`
  - `pulumi destroy --yes`
  - `pulumi stack rm dev --yes`
  - `pulumi stack ls`
- **Next:** Start lesson 3 with a fresh project.
