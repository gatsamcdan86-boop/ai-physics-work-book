# Batch 01 — 1D kinematics candidate audit

**Review date:** 2026-12-29  
**Scope:** Human-authored source IDs FF-01 to FF-09 and A-1 to A-9.  
**Status:** Preliminary independent calculation and editorial screen. Source-solution PDFs have not yet been compared. Rights clearance remains pending for all external-source text and diagrams.

## Shared conventions for the numerical checks

For this batch only, use (g=10.0\,\mathrm{m\,s^{-2}}), neglect air resistance, and use a single inertial ground frame unless a relative frame is explicitly requested. These conventions must be stated in the workbook front matter and repeated where a problem needs a special assumption. Values below are audit checks, not a replacement for full worked solutions.

## A. Free fall

| ID | Preliminary disposition | Suggested level | Independent check / required repair |
|---|---|---:|---|
| FF-01 | KEEP, subject to global assumptions | ★★ | (t=\sqrt{2(130)/10}=5.099\,s); impact speed (50.99\,m/s). Time to fall the top 75% of the distance is (\sqrt{0.75}=0.8660) of the total fall time. State no air resistance and (g=10). |
| FF-02 | IMPROVE | ★★★ | Must state launch from rest, that (5.0\,m/s^2) is the **net** acceleration during powered flight, engine cutoff after 8.0 s, no air resistance, and landing at launch elevation. Then powered rise (160\,m), cutoff speed (40\,m/s), coast rise (80\,m), maximum height (240\,m), total flight time (8+4+\sqrt{48}=18.93\,s). Without the net-acceleration clarification, rocket thrust/gravity interpretation is ambiguous. |
| FF-03 | KEEP | ★★★ | Let total fall time be (T). The condition gives ((T-1)^2=T^2/2), hence (T=3.414\,s), (H=58.28\,m). State (g=10) and no air resistance. |
| FF-04 | KEEP | ★★★ | (v_B=0.75v_A), with B 4.5 m above A: (v_A=\sqrt{144g/7}=14.34\,m/s); peak is (72/7=10.286\,m) above A. Good energy/kinematics connection. |
| FF-05 | KEEP | ★★ | A released object inherits the tower's upward velocity: (v_0=+5\,m/s). From 45 m, (t=3.541\,s), impact speed (30.414\,m/s). Explicitly say the tower is moving at constant velocity at release. |
| FF-06 | IMPROVE | ★★★ | State the elevator moves upward at constant (5\,m/s), and the ball is launched from the floor. After 1.0 s its height relative to the floor is (5.5-5.0=0.50\,m), so catch height is (32.50\,m); launch-time floor height is (27.0\,m). |
| FF-07 | IMPROVE | ★★★ | State constant elevator velocity (+3\,m/s), initial floor at ground level, and launch at (t=0). Relative to child: maximum height (2.3125\,m) above floor. Ground frame: initial ball velocity (7.5\,m/s), maximum height (4.1125\,m) above ground. |
| FF-08 | KEEP | ★★★ | During the 1.30 m window crossing in 0.14 s, speed at the top is (8.586\,m/s); release point is (3.686\,m) above the window top. State no air resistance and (g=10). |
| FF-09 | IMPROVE | ★★★ | First rock fall time (\sqrt2=1.414\,s). Second rock's fall time from 15 m with initial downward speed 10 m/s is 1.000 s. Thus release delay (t_r=0.414\,s). Replace the wording “drops” for the second rock with “is launched/released downward at 10 m/s”; state common (g) and no air resistance. |

### Free-fall editorial observations

- FF-02 is not safe to publish without resolving the meaning of “acceleration” during powered flight.
- FF-05 to FF-07 are valuable reference-frame exercises, but they need explicit uniform elevator motion. The observer inside an elevator moving at constant velocity is an inertial observer; do not accidentally introduce fictitious forces.
- The source bank has no single global (g) convention in its raw statements. A declared workbook convention is needed.
- No diagram is required for these nine candidates unless a figure materially clarifies the frame or height reference.

## B. One-dimensional constant acceleration

| ID | Preliminary disposition | Suggested level | Independent check / required repair |
|---|---|---:|---|
| A-1 | KEEP | ★★ | Let acceleration and braking durations sum to (25-6=19\,s). Since the average speed in both constant-acceleration transitions is ((25+40)/2=32.5\,m/s), total distance is (32.5(19)+40(6)=857.5\,m). Elegant use of average velocity; no extra data needed. |
| A-2 | RECONSTRUCT — BLOCKED | ★★★★★ | The source figure is essential: siding orientation, clearances and train/locomotive geometry determine the required event ordering. Do not infer missing geometry from prose. Recover the original figure and source solution before attempting a faithful reconstruction. |
| A-3 | RECONSTRUCT — BLOCKED | ★★★ | The acceleration-time graph is absent. The requested velocity and position graphs cannot be uniquely drawn without the graph and initial conditions. Recover the source graph; otherwise reject this exact candidate. |
| A-4 | IMPROVE | ★★ | State that the jet starts from rest and accelerates uniformly along the full 2.1 km runway. (v=260/3.6=72.22\,m/s), so (a=v^2/(2s)=1.242\,m/s^2). |
| A-5 | KEEP | ★★ | With constant deceleration magnitude (5\,m/s^2): stopping time (5.48\,s), stopping distance (75.076\,m). The speed-time graph is linear; the distance-from-start graph is a concave-down quadratic. Define the plotted distance as distance travelled along the road. |
| A-6 | IMPROVE; merge/cluster with A-7 | ★★★ | Relative speed is initially 10 m/s and relative deceleration is 5 m/s². Maximum closing distance before relative speed reaches zero is (10^2/(2\cdot5)=10\,m). State no reaction delay and constant deceleration. Strict collision avoidance requires (d>10\,m); 10 m is the limiting contact threshold. |
| A-7 | IMPROVE; merge/cluster with A-6 | ★★★ | With initial gap 15 m, relative closing distance is (10^2/(2a_c)=50/a_c). The limiting threshold is (a_c=50/15=3.333\,m/s^2). Strict avoidance requires a value greater than the threshold. This is the inverse-parameter counterpart of A-6; consider combining as two parts rather than printing as a near-duplicate standalone item. |
| A-8 | IMPROVE | ★★★★★ | Before the truck accelerates, the gap falls from 9.0 m to 1.5 m in 1.0 s; relative speed then is 5.0 m/s. Thereafter relative deceleration is (5+a_t). Limiting condition (25/[2(5+a_t)]=1.5) gives (a_t=3.333\,m/s^2). State constant forward truck acceleration after the one-second delay; strict avoidance requires greater than the threshold. |
| A-9 | KEEP | ★★★ | Piecewise relative-motion solution gives first contact at (t=4.2135\,s). At contact, the first car has travelled (44.324\,m) and the oncoming car (72.676\,m), summing to 117 m. Collision occurs before the first car stops (4.444 s). A good delayed-response, two-braking-vehicles problem. |

### Constant-acceleration editorial observations

- A-6 and A-7 are mathematically inverse versions of the same relative-motion model. Keep both only if they form a deliberate linked pair with a shared diagram and distinct learning purpose; otherwise combine them.
- A-8 is a meaningful extension because the leading vehicle changes its motion after a delay.
- A-2 and A-3 are not complete without their source figure/graph. No replacement data may be invented.
- For all “minimum” or “minimum separation” questions, distinguish a limiting value at which bodies just touch from a strict inequality required to avoid contact.

## C. Batch decision summary

| Preliminary status | Count |
|---|---:|
| KEEP | 7 |
| IMPROVE | 8 |
| RECONSTRUCT / BLOCKED | 2 |
| REJECT | 0 |
| **Total screened** | **17** |

The 17 count above covers FF-01–FF-09 and A-1–A-9 (18 IDs); therefore the table count must be interpreted carefully: the current item-level rows comprise 7 KEEP, 8 IMPROVE, and 2 RECONSTRUCT plus one IMPROVE/merge cluster item counted in the 8. **Correct explicit item tally: 7 KEEP, 9 IMPROVE, 2 RECONSTRUCT = 18.** No item is finally approved until source-solution comparison, rights review, and final wording are complete.

## D. Required next checks

1. Retrieve the original source solution PDFs for FF-01–FF-09 and A-1–A-9 where available; independently compare each method and numerical result.
2. Recover source figures for A-2 and A-3.
3. Confirm whether the source's intended convention is (g=9.8) or (10\,m/s^2); the checks in this batch deliberately use the proposed Bagrut convention (g=10\,m/s^2).
4. Resolve rights before publishing any verbatim wording or source diagram. The source website's disclaimer requires prior written consent for reproduction, distribution or republication.
5. Decide whether A-6/A-7 become one linked two-part problem.
