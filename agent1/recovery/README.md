# Agent 1 source recovery

The previous workflow expected `agent1/.bundle_parts/part*.b64` to concatenate into a complete ZIP. The recorded Actions run failed with `base64: invalid input` before any build step. The partial payloads are not a complete reproducible source bundle and have been removed.

Commit the editable TeX manuscript and build script directly under `agent1/`. The updated workflow no longer attempts to reassemble partial base64 fragments. Until both `agent1/build_agent1.py` and `agent1/Mechanics_Masterwork_2027.tex` are present, it reports a source-preflight warning and does not create or publish a PDF.
