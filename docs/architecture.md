# Architecture and staged integration

One canonical repository for agent-facing methodology. PWB Toolbox owns reusable numerical methods; Tradewind owns execution; website owns the MCP/API and discovery surface. Internal research rules and premium strategy implementations stay in their authorized repositories.

## Integration status and plan

- Audit existing website skills and the agentSkills.ts registry before migration. Preserve context-specific harness guidance, catalog substitutions and account access.
- Generate a versioned manifest and release bundle from reviewed skills. Consume a pinned release in website; avoid runtime fetching of mutable branches.
- Evaluate MCP extension/client support; provide discovery and retrieval through existing mechanisms or explicit fallback tools where supported. Reading instructions is not installing executable scripts.
- Preserve existing quotas, authentication and local/sandbox distinctions. Do not expose private catalog data in a public release.
- Audit Toolbox and mlfinlab for each numerical method before choosing an implementation; validate license and test coverage. No third-party code copied in this initial contribution.
- Benchmark on held-out academic papers and synthetic leakage fixtures; compare no-skills, existing PWB, external skill sets and new skills under identical budgets. Do not publish premium reference solutions.

The first eleven numerical methods and a synthetic Tradewind integration test are merged in Toolbox; website has a pinned instruction snapshot and two MCP discovery tools; plugin manifests and packaging are merged. Publication, deployed-client verification and empirical agent benchmarks remain separate deliverables. See afml-coverage.md for the extended scope.
