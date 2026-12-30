# Suggested editable project structure

The receiving AI should organise the actual workbook source in a clean repository using stable problem IDs.

```text
mechanics-masterwork/
  README.md
  book/
    main.tex
    frontmatter/
    chapters/
      01_vectors.tex
      02_kinematics_1d.tex
      03_projectile_motion.tex
      04_relative_motion.tex
      05_newtons_laws.tex
      06_friction_pulleys.tex
      07_equilibrium_torque.tex
      08_work_energy_power.tex
      09_momentum_collisions.tex
      10_circular_gravitation.tex
      11_rotation_rolling.tex
      12_oscillations.tex
      13_systems_particles.tex
      14_extensions.tex
      15_integrated_challenges.tex
    solutions/
      chapter_01_solutions.tex
      ...
  sources/
    human_authored/
    legacy_archive/
    official_bagrut/
    adaptations/
    original_questions/
  assets/
    diagrams/
      source_github/
      legacy_archive/
      original/
      manifest.csv
  audits/
    question_curation.csv
    source_register.csv
    question_budget.csv
    diagram_audit.csv
    solution_audit.csv
    curriculum_matrix.csv
    release_audit.md
  docs/
    MASTER_HANDOFF_PROMPT_FOR_NEXT_AI.md
    WORKBOOK_MASTER_SPECIFICATION.md
    ...
  scripts/
    parse_sources.py
    check_questions.py
    check_solution_pairs.py
    build_pdf.sh
    render_all_pages.sh
  output/
    previews/
    releases/
```

Do not create empty dummy questions or placeholder solutions just to make the source tree look complete. Mark a source as pending instead.
