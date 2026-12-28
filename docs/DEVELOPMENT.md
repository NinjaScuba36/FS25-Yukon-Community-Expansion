# Shared development workflow

1. Claude audits the currently installed map and mods locally. Work from verified versions, not stale downloads. Only one person/assistant edits any mod at a time.
2. Record each direct and transitive dependency in `manifests/dependencies.json`. Separate hard dependencies, optional compatibility, private gameplay mods, unused files, and material requiring permission.
3. Build original code and rights-cleared assets into a minimal expansion package. Prefer base-game references and authorized map references; never copy arbitrary installed mods into this repo. Keep optional adapters conditional and avoid duplicate specializations and fill types.
4. Test a minimal clean FS25 installation with original map, core expansion and verified required mods. Test optional integrations separately. Do not claim static validation proves gameplay.
5. Protect the owner's private active save. Back up any installed originals locally before changes. Increment version metadata; maintain stable mod filenames and exact old/new version notes.
6. Open a pull request into develop with the design, dependency changes, tests and rollback notes. Promote to main only after the release checklist passes and the owner approves.

Candidate core: Townworks, Northern Industries, NPC Buyers, Economy, contracts, original mining-water logic, world obstacle and road infrastructure logic. Candidate optional adapters: ADS, equipment lights, crane attachments, third-party maintenance and Road on Mud. Container assets and commercial building packs require audit. These are design candidates, not a statement that their source or rights have been transferred.

ChatGPT: design, planning, specifications and independent review. Claude: local source audit, implementation, game testing and packaging. Project owner: approvals, gameplay feedback and release decisions.
