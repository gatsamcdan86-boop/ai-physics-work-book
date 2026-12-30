# Batch 12 — rotation, rolling and torque

**Review date:** 2026-12-29  
**Scope:** P-1 to P-6 (6 candidates).  
**Status:** All six are blocked pending recovery or full reconstruction of their source diagrams. The missing radii, belt paths, incline geometry and contact constraints materially determine the dynamics.

## Candidate decisions

| ID | Preliminary disposition | Essential information missing |
|---|---|---|
| P-1 | RECONSTRUCT / BLOCKED | The drawing specifies the pulley layout, which block is on the rough surface, rope wrap/contact radius and direction. These are needed for torque and linear-acceleration constraints. |
| P-2 | RECONSTRUCT / BLOCKED | The belt path, disk contact/wrap geometry, surface contact and connections between masses and belt segments are only in the missing figure. |
| P-3 | RECONSTRUCT / BLOCKED | The belt/pulley layout, block location, force application and kinematic constraint are entirely figure-dependent. |
| P-4 | RECONSTRUCT / BLOCKED | The incline angle and rolling orientation come from the figure; the cylinder's moment-of-inertia model (solid or hollow) is not stated. Both affect the minimum static-friction result and the kinetic-friction comparison. |
| P-5 | RECONSTRUCT / BLOCKED | The inner-drum radius, spool's outer rolling radius and cord tangent/winding geometry are in the missing diagram. The radius of gyration does not provide these radii. |
| P-6 | RECONSTRUCT / BLOCKED | The incline angle, hoop/cylinder relative positions, mutual-friction directions and ground-contact conditions are missing. The translation/rotation constraints are not unique without them. |

## Diagram status

The supplied diagram task log lists P-1 to P-6 as blocked source-figure tasks. No corresponding P-series diagram is in the completed diagram folder. The generic block-and-tackle illustration and other rolling references are not mapped to these six prompts.

## Batch summary

| Preliminary disposition | Count |
|---|---:|
| KEEP | 0 |
| IMPROVE | 0 |
| RECONSTRUCT / BLOCKED | 6 |
| REJECT | 0 |
| **Total** | **6** |

## Required next checks

- Recover each source figure or write a fully specified original problem with a new, original diagram.
- Specify pulley/belt topology, all effective radii, cord tangent directions, incline angles, centre-of-mass constraints, rolling assumptions and moments of inertia.
- For P-5, distinguish radius of gyration from both the inner drum radius and outer contact radius.
- For P-6, specify all contact interfaces and whether the hoop/cylinder contact can slip.
- Keep all six items out of the usable problem set until complete physical models and independent worked solutions are checked.
