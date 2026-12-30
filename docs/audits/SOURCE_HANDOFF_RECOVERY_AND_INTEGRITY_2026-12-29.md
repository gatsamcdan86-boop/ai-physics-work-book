# Source handoff recovery and integrity report

**Recovery date:** 2026-12-29  
**Status:** Source intake recovered and ZIP-tested; editorial use remains governed by the locked production brief.

## Repository sources

The two handoff archives are committed on `main`:

- [Handoff part 1](https://github.com/gatsamcdan86-boop/ai-physics-work-book/blob/main/Mechanics_Masterwork_AI_Handoff_PART_1_of_2.zip) — 18,347,621 bytes.
- [Handoff part 2](https://github.com/gatsamcdan86-boop/ai-physics-work-book/blob/main/Mechanics_Masterwork_AI_Handoff_PART_2_of_2.zip) — 15,852,457 bytes.

The production branch also contains the rough-draft PDF, Schaum's reference PDF and the separate diagram ZIP. The main branch and production branch have diverged; neither branch should be force-reset. The build workflow reads the immutable source ZIPs from main and commits generated records to the production branch.

## Extraction and integrity

- The latest GitHub Actions extraction artifact was downloaded and checked.
- The unpacked package contains 78 files and approximately 43.2 MB uncompressed.
- ZIP CRC testing passed.
- The SHA-256 manifest has a self-referential entry for the manifest itself. That single self-entry does not verify; the other 77 manifest entries verify. Do not claim 78/78 manifest checks pass.
- Keep the original ZIP archives as immutable source records.

## Structured source inventory

The recovered structured CSV contains 142 unique human-authored source IDs; 79 rows are marked as requiring source figures. The 22 topic groups are:

| Group | Topic | Count |
|---|---|---:|
| FF | Free fall | 9 |
| A | One-dimensional constant acceleration | 9 |
| B | Average velocity and average speed | 9 |
| C | Instantaneous velocity and speed | 2 |
| D | Average and instantaneous acceleration | 5 |
| E | Position and displacement vectors | 3 |
| F | Two-/three-dimensional velocity | 3 |
| G | Two-/three-dimensional acceleration | 3 |
| H | Projectile motion | 11 |
| I | Uniform circular motion | 6 |
| J | One-dimensional relative motion | 3 |
| K | Two-dimensional relative motion | 5 |
| L | Newton's laws | 9 |
| M | Pulley systems | 7 |
| N | Friction systems | 9 |
| O | Circular dynamics | 7 |
| P | Rotation, rolling and torque | 6 |
| Q | Work, energy and power | 7 |
| R | Conservation of mechanical energy | 5 |
| S | Systems of particles | 8 |
| T | Momentum and impulse | 11 |
| U | Static equilibrium | 5 |
| **Total** | | **142** |

The live register is `audits/QUESTION_CURATION_REGISTER.csv`. It records all source IDs without copying third-party problem statements.

## Diagram package

The valid repository diagram archive is 431,758 bytes. Its completion log lists 91 tasks: 14 marked finished and 77 blocked. The 14 finished assets were rendered with Inkscape and visually inspected in a contact sheet for rendering integrity and restrained linework.

That visual inspection is not question approval. Each figure still needs exact question-ID mapping, physical geometry/label/direction checks, print-size inspection and rights/provenance review. Repository presence does not establish redistribution rights. Keep source assets quarantined until these checks pass.

## Provenance warning

The user-cited commit `5f11a8dfa5016d1957d1948a087692e841a08d30` contains a 26-byte ZIP placeholder, not a usable archive. The working 431,758-byte archive is a distinct repository object.

## Editorial controls

- Source candidates are not automatically accepted.
- Exact third-party wording and diagrams are not to be redistributed without permission or a suitable licence.
- Schaum's is a progression/archetype reference only; do not copy wording, solutions, diagrams or page layouts.
- Missing graphs and figures are blocking source data; do not invent values and present them as original.
- A final PDF is not approved until every question, solution, diagram, rights record, curriculum placement, font and rendered page passes the documented gates.
