# Codex minimal profile

Install locally from a checkout of this branch. Start from a project with an
empty PWB skill selection.

```sh
mkdir -p .agents/skills
cp -R /path/to/quant-skills/profiles/codex-minimal/skills/. .agents/skills/
```

| Skill | Use it for | Proof to retain |
| --- | --- | --- |
| [pwb-tradewind-replay](skills/pwb-tradewind-replay/SKILL.md) | A funded Toolbox/Tradewind replay, next-open execution, or a gross and net NAV comparison on one book | The real execution and funding checks, both cost ledgers and a passing smoke test |
| [pwb-research-receipts](skills/pwb-research-receipts/SKILL.md) | A CPCV/PBO receipt using the installed PWB research APIs | Dated event intervals, split and path counts, common dates and the aligned PBO sample |
| [pwb-paper-proposal](skills/pwb-paper-proposal/SKILL.md) | Validate arguments for a Tradewind simulator proposal and prepare a deliberate paper handoff | Separate simulator state, the expected account currency and the proposal receipt |

Invoke only the relevant skill in the task prompt. The instructions target
Toolbox 0.2.9. The offline replay takes Tradewind 0.0.9 and local fixtures.
Existing replication environments retain their original pins.

The profile is experimental. See the [paired pilot](../../docs/codex-minimal-pilot.md).
