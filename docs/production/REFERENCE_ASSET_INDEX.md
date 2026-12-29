# Source asset index and provenance

All listed original binary source assets are already in the repository's main branch. The rebuild branch uses those exact assets through a source snapshot during the reproducible CI build; it does not rely on one-off chat attachments.

| File | Role | Repository path on main | SHA-1 blob |
|---|---|---|---|
| Mechanics handoff part 1 | Detailed project instructions and source archive pages | Mechanics_Masterwork_AI_Handoff_PART_1_of_2.zip | 352d76586a295d31d6160d40025b721c9c24a1d2 |
| Mechanics handoff part 2 | Additional source pages, answer and supplemental material | Mechanics_Masterwork_AI_Handoff_PART_2_of_2.zip | f9469cfcdb6bc59755c3f6c4aa6d599d402bff8a |
| Rough draft PDF | Existing complete working compilation | Mechanics_All_Provided_Questions_Rough_Draft.pdf | b196fca521fc79639d6e0b28bdad4a9602d3bed3 |
| Diagram package | Candidate diagrams; all remain subject to mapping and rights checks | AI_Diagram_Package_Sorted.zip | 5ee0015f17ed30068dbebea7ef21feee03135bea |
| 471 Volume I | Primary visual reference | 471_Masterwork_2027_Print_Edition.pdf | 3e56f6182e8c2d3c143a430c91e6bd8630687e22 |
| 471 Part II | Advanced visual reference | 471_Masterwork_Part_II_Five_Star_Ship_Ready.pdf | c6a56e3e06e999cb31d8c99f7d07a70099e936de |
| Schaum's Outline of College Physics | Pedagogical progression and problem-architecture reference only | schaums_outline_of_college_physics.pdf | 48ab917716f12f76b01dc672c43a648d7a659f5c |

The reference SHA values above are Git object blob IDs, not cryptographic SHA-256 file hashes. The generated build manifest records SHA-256 for the exact handoff and output files used in each build.

## Reproduction method

The GitHub Actions workflow checks out this branch and a read-only snapshot of main, tests both ZIPs, extracts the handoff, reassembles the 283 page-aligned PDF segments, builds the six-page editorial front matter and two-page correction insert, extracts the E001–E142 companion set, generates the register, splits the full PDF into files below 24.99 MiB, and commits the generated sources and outputs back to this branch.

## Rights and confidentiality

Do not copy third-party question wording, diagrams, Schaum's text or solutions into new public materials without permission. The original source bank is used to map candidate IDs, topic coverage and figure dependencies. The companion problem set uses independently written counterparts. The supplied diagram archive stays in a quarantine folder until each asset is individually cleared.
