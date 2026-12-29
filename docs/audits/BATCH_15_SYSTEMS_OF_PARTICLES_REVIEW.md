# Batch 15 — systems of particles

**Review date:** 2026-12-29  
**Scope:** S-1 to S-8 (8 candidates).  
**Status:** Preliminary independent calculation/editorial screen. Source-solution comparison, rights clearance and complete worked solutions remain open.

## Candidate decisions

| ID | Preliminary disposition | Level | Score | Independent check / required repair |
|---|---|---:|---:|---|
| S-1 | KEEP | ★★★★ | 9.5/10 | Let mass 1 begin at \(x_1(0)=-x_{01}\), mass 2 at \(x_2(0)=+x_{02}\), with the CM at \(x=0\). The relative oscillation frequency is \(\u03c9=\\sqrt{k(1/m_1+1/m_2)}\). Then \(x_1(t)=-x_{01}+\\frac{m_2}{m_1+m_2}\u0394L(1-\\cos\u03c9t)\) and \(x_2(t)=x_{02}-\\frac{m_1}{m_1+m_2}\u0394L(1-\\cos\u03c9t)\). State the signed coordinate convention and negligible spring mass. The original difficulty label must be converted to the permitted four-tier system; ★★★★ is not an allowed final label. |
| S-2 | RECONSTRUCT / BLOCKED | — | — | The incline angle and which way the plane rises are missing. For relative down-slope travel L, the wedge displacement magnitude would be \(m_1L\\cos\u03b8/(m_1+m_2)\), opposite the block's horizontal relative motion. A unique numerical result and direction require \u03b8 and orientation. |
| S-3 | IMPROVE | ★★★ | 8.5/10 | Assuming capsule mass 2200 kg excludes the passenger, horizontal CM conservation gives capsule displacement \u0394x=\((80/2280)(1.8)=0.06316\\,m\) to the right. The passenger's 0.40 m rise does not uniquely determine vertical capsule displacement without the external vertical-support/buoyancy model. Ask for horizontal displacement only or specify vertical isolation. |
| S-4 | KEEP | ★★★ | 9.0/10 | Initially total momentum is zero and the ball's velocity relative to the cannon is 53 m/s. Taking the shot direction positive, \(v_c=-\\frac{60(53)}{1400+60}=-2.178\\,m/s\); \(v_b=53+v_c=50.822\\,m/s\) relative to Earth. |
| S-5 | IMPROVE | ★★★ | 8.0/10 | Remaining container-plus-water mass is \(m(t)=120-1.2t\\,kg\). If the water leaves with zero vertical velocity relative to the container (no momentum-flux/thrust term), \(F(t)=m(t)g\) at constant velocity and \(F(t)=m(t)(g+0.4)\) for upward acceleration. A real leak has a relative exit speed; specify it or explicitly neglect the momentum-flux term. The stated 0.8 m/s lift speed is unnecessary for these ideal force equations. |
| S-6 | KEEP | ★★★ | 9.0/10 | With no external horizontal force, \(m_1v_1=-m_2v_2\) and \(\frac12k\u0394L^2=\frac12m_1v_1^2+\frac12m_2v_2^2\). Thus \(|v_1|=\u0394L\\sqrt{\\frac{k m_2}{m_1(m_1+m_2)}}\) and \(|v_2|=\u0394L\\sqrt{\\frac{k m_1}{m_2(m_1+m_2)}}\), in opposite directions. |
| S-7 | KEEP | ★★★ | 9.0/10 | If the incoming sand has zero horizontal speed and is brought to belt speed \(v=1.3\\,m/s\), the motor supplies horizontal momentum at rate \(F=\u0307m v=5(1.3)=6.5\\,N\). Ideal motor power is \(P=Fv=\u0307m v^2=8.45\\,W\). State negligible losses and zero initial horizontal velocity. |
| S-8 | KEEP | ★★★★★ | 9.5/10 | Ideal rocket equation: stage 1 \(\u0394v_1=2800\\ln(1250/500)=2565.6\\,m/s\). Removing the 200 kg lower stage leaves 300 kg for stage 2; \(\u0394v_2=2800\\ln(300/140)=2134.0\\,m/s\). Total \(\u0394v\\approx4699.6\\,m/s\). Thrust at 2.4 kg/s is \(F=\u0307m u=6720\\,N\). Assume no staging impulse and negligible external force. |

## Batch summary

| Preliminary disposition | Count |
|---|---:|
| KEEP | 5 |
| IMPROVE | 2 |
| RECONSTRUCT / BLOCKED | 1 |
| REJECT | 0 |
| **Total** | **8** |

## Required next checks

- S-1 needs a clean signed axis definition and the final star tier corrected to ★★★ or ★★★★★; the four-star tier is prohibited by the locked specification.
- S-2 remains blocked until the incline angle and direction are specified.
- S-3 must distinguish horizontal CM conservation from the vertical displacement affected by buoyancy/support.
- S-5 must state the outflow-relative-velocity assumption; a leaking bucket is not automatically a zero-thrust variable-mass system.
- S-4, S-6, S-7 and S-8 are strong candidates, pending source-solution comparison, rights review, full worked solutions and 2027 scope placement.
