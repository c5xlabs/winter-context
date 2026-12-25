# GitHub description, homepage, and topics

A repository's GitHub description and topics are what a reader sees before opening it: in search results, in topic
listings, and on the organization's front page. The description says what the repository is; the topics are how people
browsing GitHub for this kind of work find it. The homepage, shown on the repository's own page, links the site that
introduces its product.

## Description (`wctx:github-description`)

One sentence that says what the repository is for its reader: the README lede, compressed. It names no parts, files, or
technologies it contains; a reader who wants those opens the repository. It is plain text without a trailing period, and
it changes whenever the lede does.

## Homepage (`wctx:github-homepage`)

A repository that holds one of the products Winter's site introduces, `winter`, `winter-workspace`, or `winter-fleet`,
sets the site's address, <https://winter.c5xlabs.com/>, as its homepage. Any other leaves the homepage empty.

The documentation link in each product's README is a different address: <https://winter.c5xlabs.com/docs/> for `winter`,
<https://winter.c5xlabs.com/docs/workspace/> for `winter-workspace`, and <https://winter.c5xlabs.com/docs/fleet/> for
`winter-fleet`.

## Topics (`wctx:github-topics`)

Topics are the tags people already search, in the spelling they already use. A public repository takes up to 15 topics:
the main language it is written in, then the topics below that are true of it, most-used first. When more are true, it
keeps those that say most about what it is. A product or governance repository has at least 10; a supporting repository
may have only a few. A private repository takes none. Of a synonym pair, such as `mcp` and `model-context-protocol`,
`neovim` and `nvim`, or `git-worktree` and `worktree`, it takes the more-used spelling and adds the other only while it
is under 15. It invents no topics of its own. A topic is true when the repository is that thing or works with it:
`claude-code` belongs on a repository that installs into Claude Code, not on every repository an agent helped write.

Ordered by how many public repositories carried each topic on GitHub in December 2026.

| Topic                             | Repositories | Take it when the repository                                          |
| --------------------------------- | -----------: | -------------------------------------------------------------------- |
| `ai-agents`                       |         560k | Is built for or around AI agents                                     |
| `docker`                          |         270k | Runs or orchestrates Docker containers                               |
| `llm`                             |         220k | Works directly with language models                                  |
| `cli`                             |         190k | Ships a command-line program                                         |
| `mcp`                             |         160k | Provides or consumes Model Context Protocol servers                  |
| `claude-code`                     |         160k | Installs into, configures, or drives Claude Code                     |
| `developer-tools`                 |         110k | Is a tool developers run                                             |
| `claude`                          |          86k | Works with Claude models or Claude's own tools                       |
| `git`                             |          75k | Manages git repositories                                             |
| `codex`                           |          69k | Installs into, configures, or drives Codex                           |
| `agent-skills`                    |          67k | Ships skills that agents load                                        |
| `model-context-protocol`          |          59k | Provides or consumes Model Context Protocol servers                  |
| `docker-compose`                  |          59k | Runs services through Docker Compose                                 |
| `openai`                          |          57k | Works with OpenAI models or OpenAI's own tools                       |
| `productivity`                    |          53k | Saves the people or agents using it time                             |
| `terminal`                        |          41k | Runs in, or manages, the terminal                                    |
| `testing`                         |          39k | Tests software, or exists to test it                                 |
| `anthropic`                       |          34k | Works with Anthropic models or Anthropic's own tools                 |
| `documentation`                   |          34k | Is a documentation site or its source                                |
| `agentic-ai`                      |          33k | Applies agents to doing work, not only answering questions           |
| `multi-agent`                     |          30k | Coordinates several agents                                           |
| `prompt-engineering`              |          28k | Is about writing the instructions agents follow                      |
| `tui`                             |          23k | Ships a terminal user interface                                      |
| `ai-tools`                        |          20k | Is a tool for working with AI                                        |
| `opencode`                        |          16k | Installs into, configures, or drives OpenCode                        |
| `software-engineering`            |          16k | Is about how software is engineered                                  |
| `llm-evaluation`                  |          16k | Measures how well models or agents do a task                         |
| `neovim`                          |          15k | Extends or integrates with Neovim                                    |
| `coding-agents`                   |          14k | Is for agents that write software                                    |
| `workflow-automation`             |          13k | Automates a multi-step workflow                                      |
| `monorepo`                        |          12k | Develops many repositories or packages together                      |
| `llm-agents`                      |          12k | Is built on agents driven by language models                         |
| `ai-coding`                       |          11k | Is for writing software with AI                                      |
| `vibe-coding`                     |         9.8k | Is for building software by directing AI rather than typing the code |
| `orchestration`                   |         8.2k | Orchestrates services, processes, or agents                          |
| `code-generation`                 |         8.1k | Generates code                                                       |
| `tmux`                            |         8.1k | Runs or manages tmux sessions                                        |
| `autonomous-agents`               |         7.4k | Runs agents without a person at each step                            |
| `agent-orchestration`             |         6.6k | Coordinates and schedules the work of many agents                    |
| `nvim`                            |         6.1k | Extends or integrates with Neovim                                    |
| `agentic-workflow`                |         5.8k | Defines how agents carry work from start to finish                   |
| `context-engineering`             |         5.7k | Holds or governs the context agents work from                        |
| `neovim-plugin`                   |         5.6k | Is a Neovim plugin                                                   |
| `product-management`              |         4.9k | Plans a product, or governs how one is planned                       |
| `evals`                           |         4.8k | Measures how well models or agents do a task                         |
| `spec-driven-development`         |         3.9k | Holds or governs specs that agents build from                        |
| `agentic-coding`                  |         3.7k | Shapes how software is built with coding agents                      |
| `git-worktree`                    |         2.9k | Manages git worktrees                                                |
| `agent-harness`                   |         2.9k | Is, or governs, the harness agents work in                           |
| `workspace`                       |         2.6k | Manages development workspaces                                       |
| `developer-experience`            |         2.0k | Improves how developers work day to day                              |
| `development-environment`         |         1.9k | Creates or manages development environments                          |
| `harness-engineering`             |         1.8k | Holds or governs the harness agents work in                          |
| `local-development`               |         1.5k | Runs an application's development setup on the developer's machine   |
| `developer-productivity`          |         1.4k | Makes developers measurably faster                                   |
| `github-issues`                   |         1.1k | Files or manages GitHub issues                                       |
| `ai-orchestration`                |          830 | Orchestrates AI models or agents                                     |
| `worktree`                        |          710 | Manages git worktrees                                                |
| `software-factory`                |          660 | Turns a backlog into delivered software with little human handling   |
| `agentic-development`             |          420 | Is for developing software with agents                               |
| `parallel-agents`                 |          370 | Runs several agents at once on separate work                         |
| `multi-repo`                      |          340 | Coordinates work across several repositories                         |
| `autonomous-coding`               |          280 | Writes and lands code without a person at each step                  |
| `workspace-manager`               |          240 | Manages workspaces                                                   |
| `ephemeral-environments`          |           99 | Creates environments that are torn down after use                    |
| `polyrepo`                        |           73 | Develops a product spread across many repositories                   |
| `background-agents`               |           67 | Runs agents in the background, away from the developer's session     |
| `agentic-development-environment` |           64 | Is an environment built for agents to develop software in            |
| `meta-repo`                       |           37 | Is a repository that assembles or manages other repositories         |
| `ai-software-factory`             |           21 | Turns a backlog into delivered software with AI agents               |
| `process-compose`                 |           17 | Runs services through process-compose                                |
