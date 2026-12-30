# Batch 02 — average velocity and average speed candidate audit

**Review date:** 2026-12-29  
**Scope:** Human-authored source IDs B-1 to B-9.  
**Status:** Preliminary independent screen. Source-solution comparison and rights clearance remain pending.

## Audit conventions

Use a positive x direction along the initial route. Average velocity is signed displacement divided by elapsed time; average speed is total path length divided by elapsed time. All intervals exclude unspecified delivery/waiting time unless explicitly stated.

## Candidate decisions

| ID | Preliminary disposition | Suggested level | Independent check / editorial reasoning |
|---|---|---:|---|
| B-1 | REJECT as a standalone item; optional oral warm-up | ★ | (v_{avg}=2.3(330)=759\,m/s); distance in 0.25 s is 189.75 m if the motion is straight and direction does not change. This is only a one-step multiplication; little independent learning value. It may be used as a quick starter but does not deserve a full workbook problem slot. |
| B-2 | KEEP | ★★ | Equal uphill/downhill distances (d): (v_{avg, speed}=2d/(d/50+d/80)=61.54\,km/h). Good foundational test of why the arithmetic mean is wrong for equal distances. |
| B-3 | RECONSTRUCT — BLOCKED | ★★ | The velocity-time graph is missing. Average velocity requires signed area/displacement; average speed requires total absolute area/distance. Recover the exact graph and time interval or reject this source item. |
| B-4 | REJECT as written | — | The problem does not determine unique values of (a) and (b). For a linear positive speed (s(t)=at+b), its time average is automatically ([s(t_1)+s(t_2)]/2). If motion never reverses, average velocity equals average speed as well. The requested condition is an identity, not enough information to solve for two constants. Reconstruct only if the original source solution reveals a missing condition. |
| B-5 | KEEP as an extension candidate | ★★★ | (x(2)=-7\,m), (x(3.5)=-55.75\,m), displacement (-48.75\,m), average velocity (-32.5\,m/s), average speed (32.5\,m/s). On (2\le t\le3.5), (v(t)=-6t^2+4t+3<0), so motion is monotonic in the negative direction. It is mathematically useful, but calculus/derivative treatment must be labelled as an extension unless verified as allowed in the target Physics syllabus. |
| B-6 | RECONSTRUCT — BLOCKED | ★★★ | The position-time graph is missing. The graph's turning points and vertical changes determine distance and displacement. Recover the graph; do not invent it. |
| B-7 | IMPROVE | ★★★ | Assuming both houses lie beyond the parked truck along the same straight road, with the driver walking back to the truck along the same route and no delivery/wait time: time to second delivery (=6.5/70+3.5/5=111/140\,h). Displacement and distance are both 10 km, so average velocity and speed are both 12.61 km/h. Return-to-truck time (=209/140\,h); displacement 6.5 km, path length 13.5 km; average velocity 4.354 km/h, average speed 9.043 km/h. The route geometry and zero waiting time must be explicit. |
| B-8 | KEEP | ★★ | Let (AB=L); then (BC=L/2) backwards. Total distance (3L/2), displacement (L/2), time (L/2+L/6=2L/3). Average velocity (0.75\,m/s) to the right; average speed (2.25\,m/s). Good compact contrast between displacement and distance. |
| B-9 | IMPROVE | ★★★ | Define (AB=L_1>0), (BC=L_2>0) with the second leg directed left. Then (ar v=(L_1-L_2)/(L_1/s_1+L_2/s_2)), (ar s=(L_1+L_2)/(L_1/s_1+L_2/s_2)), so (ar v=\frac{L_1-L_2}{L_1+L_2}\bar s). This is a strong symbolic result, but the segment lengths and signed direction must be introduced. |

## Key editorial findings

- B-4 is mathematically underdetermined as written and should not be rescued by silently inventing extra conditions.
- B-3 and B-6 are graph-dependent. Their missing figures are essential source data, not optional illustration.
- B-7 is useful because it distinguishes average speed from average velocity over a multi-stage route, but it needs a precise route diagram/description and explicit treatment of waiting time.
- B-9 is the strongest conceptual derivation in this batch once the two segment lengths and sign convention are defined.
- B-1 is too slight for a full question slot; keep only as a short verbal check if a chapter needs a very first warm-up.

## Batch count

| Preliminary disposition | Count |
|---|---:|
| KEEP | 3 |
| IMPROVE | 2 |
| RECONSTRUCT / BLOCKED | 2 |
| REJECT | 2 |
| **Total screened** | **9** |

No item is finally approved until the source solution has been compared, the wording is rewritten with sufficient originality, and the rights review is complete.
