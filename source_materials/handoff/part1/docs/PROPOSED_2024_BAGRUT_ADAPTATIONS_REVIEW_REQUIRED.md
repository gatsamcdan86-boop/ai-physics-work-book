# Six proposed 2024 Bagrut-style adaptations — verify provenance before use

## Critical status warning

A previous assistant session drafted the following six original practice problems and labelled them as adaptations from **Israeli Physics Bagrut — Summer 2024, Form 36361, Questions 1–6**. The exact question-to-topic mapping and source content were not preserved in a downloadable source register. Therefore:

- Treat these as **proposed new Bagrut-style practice problems**, not yet verified adaptations.
- The next AI must inspect the official original paper and confirm whether each problem genuinely corresponds to the cited question.
- If the mapping is not exact, relabel the problem as an original Bagrut-style problem or correct its provenance.
- Do not represent any one as a verbatim official question.
- The official paper is referenced at `https://meyda.education.gov.il/sheeloney_bagrut/2024/9/HEB/36361.pdf`; verify this URL and form/session information before publication.

The six problems below are new practice statements with changed data, designed as plausible examination-style exercises. Their numerical calculations were checked in the previous session, but the next AI should independently redo the full verification.

---

## BAG24-A1 — Two cars, velocity graphs and a shared stopping point

**Provisional level:** ★★★  
**Provisional source note:** Previously attributed to 2024 Summer Form 36361, Q1 — **verify before attributing**.

Two cars A and B move along a straight road. At `t=0`, both are at `x=0`. Positive direction is to the right. During the first 8.0 s, the velocities change uniformly:

- Car A changes from +14 m/s to +10 m/s.
- Car B changes from +2.0 m/s to +10 m/s.

At `t=8.0 s`, car A continues with the same constant acceleration until it stops. Car B begins to decelerate uniformly at that instant and stops at the same location as car A.

(a) Find the acceleration of each car during the first eight seconds.  
(b) Find each car's displacement during the first eight seconds.  
(c) Find the stopping location of car A and the time at which it stops.  
(d) Find the time taken by car B to stop after t=8.0 s.  
(e) How much later than car A does car B reach the stopping location?

### Checked solution

`a_A=(10-14)/8=-0.50 m/s²` and `a_B=(10-2)/8=+1.00 m/s²`.

`Delta x_A = ((14+10)/2)*8 = 96 m`; `Delta x_B=((2+10)/2)*8=48 m`.

Car A brakes from 10 m/s at 0.50 m/s², so its braking time is 20 s and braking displacement is 100 m. Its stopping position is `96+100=196 m`, and it stops at `t=28 s`.

Car B must travel `196-48=148 m` while slowing uniformly from 10 m/s to zero. Average speed is 5 m/s, so braking time is 29.6 s. It stops at `t=37.6 s`, which is 9.6 s after car A.

**Answers:** accelerations -0.50 and +1.00 m/s²; initial-stage displacements 96 m and 48 m; common stop 196 m; stopping times 28.0 s and 37.6 s; time difference 9.60 s.

**Diagram needed:** Two labelled velocity-time lines from (0,14) to (8,10) and (0,2) to (8,10), axes and units. A later braking phase can be shown with the calculated stopping points if useful.

---

## BAG24-A2 — Experimental determination of mass and friction

**Provisional level:** ★★★  
**Provisional source note:** Previously attributed to 2024 Summer Form 36361, Q2 — **verify before attributing**.

A block rests on a rough horizontal table. A horizontal force F is applied. Once the block is sliding, its acceleration is measured. Use g=10 m/s². The coefficient of kinetic friction is `mu_k`; the coefficient of static friction is `mu_s=0.30`.

| F (N) | 2.0 | 2.8 | 3.6 | 4.4 | 5.2 |
|---:|---:|---:|---:|---:|---:|
| a (m/s²) | 0.5 | 1.5 | 2.5 | 3.5 | 4.5 |

(a) Draw and label the free-body diagram for the sliding block.  
(b) Derive an expression for a as a function of F, m, `mu_k`, and g.  
(c) Use the data to determine the block's mass and `mu_k`.  
(d) The block is initially at rest. A force of 2.2 N is then applied. Determine its acceleration and explain why the sliding-data equation must not be used.

### Checked solution

For sliding motion, `N=mg`, `f_k=mu_k*mg`, and `F-f_k=ma`. Hence `a=F/m-mu_k*g`.

The a(F) slope is `1/m=1.0/0.8=1.25 kg^-1`, so `m=0.80 kg`. The intercept is -2.0 m/s², so `mu_k*g=2.0` and `mu_k=0.20`.

At rest, the maximum static friction is `mu_s*mg=0.30*0.80*10=2.4 N`. The 2.2 N applied force is below this value, so static friction balances it and the block remains at rest (`a=0`).

**Answers:** m=0.80 kg, `mu_k=0.20`, and in part (d) acceleration zero.

**Diagram needed:** One free-body diagram and a(F) data plot. Verify the data points and line placement.

---

## BAG24-A3 — Rotating arm and conical pendulum

**Provisional level:** ★★★  
**Provisional source note:** Previously attributed to 2024 Summer Form 36361, Q3 — **verify before attributing**.

A horizontal arm of length `a=2.00 m` rotates at constant angular speed about a vertical axis through one end. A small mass `m=0.50 kg` is attached at the outer end by a light string of length `ell=1.50 m`. The mass moves in a horizontal circle. The string makes angle `theta=30 degrees` with the vertical and leans outward. Neglect air resistance and use `g=10 m/s²`.

(a) Draw the forces on the mass.  
(b) Find string tension.  
(c) Find circular-path radius, angular speed, and frequency.  
(d) The string withstands maximum tension 10.0 N. Find the largest angle with vertical without breaking.  
(e) Find corresponding maximum angular speed and frequency.

### Checked solution

`r=a+ell*sin(theta)=2+1.5*0.5=2.75 m`.

Vertical balance: `T*cos(theta)=mg`, so `T=mg/cos(30)=5.77 N`.

Radial equation: `T*sin(theta)=m*omega²*r`. Combining gives `omega=sqrt(g*tan(theta)/r)=1.449 rad/s`, and `f=omega/(2*pi)=0.231 Hz`.

At `T_max=10 N`, vertical balance gives `cos(theta_max)=mg/T_max=0.5`, hence `theta_max=60 degrees`. Then `r_max=2+1.5*sin(60)=3.299 m`, `omega_max=sqrt(10*tan(60)/3.299)=2.291 rad/s`, `f_max=0.365 Hz`.

**Answers:** T=5.77 N; r=2.75 m; omega=1.449 rad/s; f=0.231 Hz; maximum angle 60 degrees; omega_max=2.291 rad/s; f_max=0.365 Hz.

**Diagram needed:** Rotating axis, horizontal arm, string, theta reference to vertical, mass and circular path.

---

## BAG24-A4 — Collision, impulse and average force

**Provisional level:** ★★★  
**Provisional source note:** Previously attributed to 2024 Summer Form 36361, Q4 — **verify before attributing**.

Two small blocks A and B move toward one another on a smooth horizontal track. Take rightward positive. Block A has mass 0.200 kg. Immediately before collision, `v_Ai=+4.0 m/s`, `v_Bi=-2.0 m/s`. Immediately after, `v_Af=+1.0 m/s`, `v_Bf=+7.0 m/s`. Contact time is 10.0 ms. Net external impulse on the two-block system during collision is negligible.

(a) Determine mass of B.  
(b) Find impulse exerted on A by B, including direction.  
(c) Find average force on A by B.  
(d) State impulse on B by A and explain.  
(e) Check kinetic-energy conservation.

### Checked solution

Momentum conservation: `0.2*4 + m_B*(-2) = 0.2*1 + m_B*7`, so `m_B=0.0667 kg`.

Impulse on A: `J_A=m_A*(v_Af-v_Ai)=0.2*(1-4)=-0.600 N s` (leftward).

`Delta t=0.0100 s`, hence average force on A is `-60.0 N` (leftward). By Newton's third law, impulse on B is +0.600 N s. Initial and final kinetic energies are both approximately 1.733 J, so the collision is elastic within rounding.

**Answers:** m_B=0.0667 kg; J_A=-0.600 N s; F_avg=-60.0 N; J_B=+0.600 N s; KE conserved.

**Diagram:** Two blocks moving towards each other; use a velocity-state line or simple before/after vector diagram.

---

## BAG24-A5 — Work from a force-position graph

**Provisional level:** ★★★  
**Provisional source note:** Previously attributed to 2024 Summer Form 36361, Q5 — **verify before attributing**.

A block of mass 1.50 kg starts from rest on a rough horizontal surface. `mu_k=0.25`. A horizontal force F acts to the right until the block reaches `x_A=4.00 m`. Use g=10 m/s². The F(x) graph is: 6.0 N from x=0 to2.00 m; then a linear increase from 6.0 N to14.0 N between x=2.00 and4.00 m. At A, the applied force is removed; the block continues sliding until it stops at B.

(a) Find work by applied force from 0 to A.  
(b) Find work by friction.  
(c) Find speed at A.  
(d) Find stopping position x_B.  
(e) In a second trial, the force has the same horizontal component but also a constant 4.0 N upward component, without lifting the block. Is the stopping position before, at, or beyond B? Explain.

### Checked solution

Work is area under F(x): `W_F=6*2 + ((6+14)/2)*2 =32 J`.

Normal force `N=mg=15 N`, so `f_k=0.25*15=3.75 N`; friction work over 4 m is `-15 J`.

Net work is 17 J, so `0.5*m*v_A²=17`, yielding `v_A=4.76 m/s`.

After A, friction removes 17 J, so additional distance is `17/3.75=4.533 m`, giving `x_B=8.53 m`.

The upward force reduces the normal force and friction, so the block reaches A with more kinetic energy and decelerates less afterwards. Therefore the new stopping position is beyond B.

**Answers:** W_F=32 J; W_f=-15 J; v_A=4.76 m/s; x_B=8.53 m; second trial stops beyond B.

**Diagram:** F(x) graph, plus a simple force diagram of an upward-angled pull.

---

## BAG24-A6 — Gravitation and satellite periods

**Provisional level:** ★★★  
**Provisional source note:** Previously attributed to 2024 Summer Form 36361, Q6 — **verify before attributing**.

A spherical planet has mass `M=6.00e24 kg` and radius `R=6.00e6 m`. Use `G=6.67e-11 N m²/kg²`. Satellite 1 moves in a circular orbit of radius `r1=3R`; satellite 2 moves in a circular orbit `r2=5R`. Neglect satellite masses and other bodies.

(a) Find gravitational acceleration at the surface.  
(b) Find radial acceleration of satellite 1.  
(c) Find orbital period of satellite 1 in seconds and hours.  
(d) Find `T2/T1`.  
(e) Would the ratio change for another central planet if the same orbital radii were maintained?

### Checked solution

At the surface `g=GM/R²≈11.1 m/s²`. At `3R`, acceleration is `g/9≈1.24 m/s²`.

Circular orbit: `GMm/r² = m*4*pi²*r/T²`, hence `T=2*pi*sqrt(r³/(GM))`. For `r1=18e6 m`, `T1≈2.40e4 s≈6.66 h`.

Kepler scaling gives `T proportional r^(3/2)`, so `T2/T1=(5/3)^(3/2)=2.15`. The central mass cancels, so the ratio is unchanged for another planet under the same ideal assumptions.

**Answers:** g≈11.1 m/s²; a_r1≈1.24 m/s²; T1≈2.40e4 s≈6.66 h; T2/T1≈2.15.

**Diagram:** Planet and two concentric circular orbits, not to scale.

---

## Mandatory follow-up

Before any of these is included as an official-paper adaptation, compare the official Summer 2024 Form 36361 paper against each proposed item and verify the question number and topic. If the mapping is false or unprovable, reclassify the item as original Bagrut-style practice. The numerical solutions should also be independently recalculated by the receiving AI.
