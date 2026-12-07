# Codex compatibility tracking

Product behavior changes independently of this guide. A documentation check
confirms a claim against the linked official source; a runtime test exercises
a named version and surface. Neither implies support for every Codex client.

## Current evidence

| Surface or example | Documentation checked | Runtime evidence | Status and limitations |
|---|---|---|---|
| [Custom agents](modules/08-subagents/README.md), [agent examples](examples/agents/), and [agent configuration](examples/config/config.toml) | 2026-12-07: [custom-agent schema](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agent-file-schema), [global settings](https://learn.chatgpt.com/docs/agent-configuration/subagents#global-settings) | No live spawn/permission test in this update | Schema aligned. Custom files cannot override parent sandbox, approval, or MCP settings. Agent instructions are behavioral guidance, not enforced read-only access. |
| [CLI commands](modules/02-cli-and-surfaces/README.md) | 2026-12-07: [developer commands](https://learn.chatgpt.com/docs/developer-commands#built-in-slash-commands) | macOS CLI `0.160.1`: `codex --version` only | Command names checked in documentation; interactive commands and authentication were not exercised. Availability may differ by client. |
| [Sandbox and approvals](modules/01-sandbox-and-approvals/README.md) | Subagent inheritance: 2026-12-07, [schema](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agent-file-schema). Other guidance: historical 2026-07-24 check; [official security guide](https://developers.openai.com/codex/security) | No dedicated permission-boundary test recorded | Other sandbox guidance needs current revalidation. Choose parent permissions before spawning; do not infer isolation from an agent's name or instructions. |
| [AGENTS.md](modules/04-agents-md/README.md) and [skills](modules/05-engineering-skills/README.md) | Historical module checks: 2026-07-24 and 2026-07-31; [instructions](https://developers.openai.com/codex/guides/agents-md), [skills](https://developers.openai.com/codex/skills) | Metadata and local links checked by repository validation; no new discovery/precedence test | Structural validation does not prove runtime discovery or instruction loading. |
| [Validation hook](examples/hooks/validate-on-stop/hooks.json), [plugin lab](modules/11-automation-plugins-hooks/README.md), and automations | Historical module check: 2026-07-24; [hooks](https://developers.openai.com/codex/hooks), [plugins](https://developers.openai.com/codex/plugins/build), [automations](https://developers.openai.com/codex/app/automations) | No new trust, install/remove, or scheduled-run test | Needs current runtime revalidation; inspect commands and permissions before enabling. |
| [Model-routing hook](examples/hooks/model-routing/README.md) | Historical check: 2026-09-15; [official hooks](https://learn.chatgpt.com/docs/hooks) | Unit/subprocess contracts tested; original development CLI `0.143.0` | Experimental. No demonstrated live-app routing, minimum compatible version, or token savings. Confirm the actual child model. |
| [Engineering-loop seed measurements](resources/engineering-loop-measurement.md) | Historical experiment: 2026-07-31 | CLI `0.143.0`, `gpt-5.6-sol`, medium effort; six runs across two tasks | Historical evidence only. Browser interaction was unverified. Personal skills were visible and run order was fixed. Re-run separately for new models/runtimes. |

“Needs current revalidation” is an explicit evidence gap, not a claim that the
example fails. Keep the original verification date until the relevant check
has actually been repeated.

## Updating this record

When changing a version-sensitive claim or example:

1. Read its current official source and record the date and exact surface.
2. Correct dependent modules and copy-ready configuration together.
3. Record the runtime version, command or interaction, observed result, and
   limitations. If only documentation was checked, say so.
4. Run [repository checks](CONTRIBUTING.md#local-validation) and the relevant
   example's own verification. Record new benchmark runs separately from the
   historical seed receipts.
5. Update this table and the affected section's verification note. Do not
   refresh all module dates based on one successful structural check.

Before adopting an untested example, perform its bounded exercise in a
throwaway repository. Hook trust, plugin installation, connector access, and
permission enforcement require runtime evidence in the intended client.
