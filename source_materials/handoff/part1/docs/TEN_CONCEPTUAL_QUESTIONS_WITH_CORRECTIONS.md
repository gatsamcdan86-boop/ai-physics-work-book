# Ten conceptual mechanics questions supplied by the user

These should be incorporated into the appropriate chapter as short conceptual checkpoints or small worked examples. Do not automatically cluster them all in one miscellaneous chapter.

## HS-01 — Do heavier objects fall more slowly than lighter objects?

**Question:** Do heavier objects fall more slowly than lighter objects?

**Correct physics:** In vacuum, all bodies at the same location experience the same gravitational acceleration, independent of mass. Newton's second law gives `mg = ma`, so `a=g`. Equal acceleration yields equal speeds only when initial velocities and elapsed times are equal. Air resistance can produce different terminal speeds and different actual fall times.

**Teaching use:** Short misconception check at the beginning of free fall. ★

## HS-02 — Why do objects float in liquids denser than themselves?

**Question:** Why do objects float in liquids denser than themselves?

**Correct physics:** For a fully immersed object, buoyancy is `F_B = rho_fluid*g*V`. Its weight is `W = rho_object*g*V`. If the object's average density is lower, buoyancy exceeds weight while fully submerged and the object rises. At floating equilibrium, `V_sub/V_total = rho_object/rho_fluid`.

**Teaching use:** Fluids/buoyancy bridge. Mark as an adjacent-topic or extension section if buoyancy is outside the chosen mechanics scope. ★★

## HS-03 — Derive centripetal acceleration from circular coordinates

**Question:** A particle moves around a circle with `x=R cos(theta)` and `y=R sin(theta)`. Derive the acceleration.

**Correct physics:** Write `r = R(cos(theta)i + sin(theta)j)`. Let `omega=dtheta/dt` and `alpha=domega/dt`. Differentiation gives `v = R*omega*(-sin(theta)i + cos(theta)j)` and `a = R*alpha*(-sin(theta)i + cos(theta)j) - R*omega^2*(cos(theta)i + sin(theta)j)`. The radial inward term has magnitude `R omega^2 = v^2/R`; the tangential term is `R alpha`. Only for uniform angular speed does the tangential term vanish.

**Teaching use:** Derivation in circular motion. ★★★ or ★★★★★ depending on expected mathematical independence.

## HS-04 — Why does free fall feel weightless?

**Question:** How can you feel weightless when gravity is still pulling down?

**Correct physics:** Gravity has not disappeared. In ideal free fall the body and its support accelerate together under gravity, so the normal/support force is zero. Apparent weight corresponds to the support force, not the gravitational force.

**Teaching use:** Newton's laws and apparent weight. ★

## HS-05 — Centripetal acceleration versus centrifugal force

**Question:** What is the difference between centripetal acceleration and centrifugal force?

**Correct physics:** In an inertial frame, centripetal acceleration is inward; the inward net force producing it is real. In a rotating frame, an outward centrifugal pseudo-force is introduced to write equations in that non-inertial frame. Do not put a centrifugal pseudo-force on an inertial-frame free-body diagram.

**Teaching use:** Circular motion and reference frames. ★★/★★★

## HS-06 — Energy versus power

**Question:** What is the difference between energy and power?

**Correct physics:** Energy is a stored/transferred quantity measured in joules. Power is the rate of energy transfer, measured in watts (`1 W = 1 J/s`). A constant 1000 W over one hour transfers 3.6 MJ.

**Teaching use:** Short conceptual warm-up in work/energy/power. ★

## HS-07 — Two identical cars colliding head-on

**Question:** Two identical cars collide head-on at the same speed in opposite directions. Compare the collision with one car hitting a solid wall at the same speed.

**Correct physics:** In the centre-of-mass frame, symmetry makes each car's velocity reverse/come to rest in the appropriate idealised perfectly inelastic comparison. However, impact force cannot be determined from speed alone. Impulse, collision duration, deformation, structural response, and collision symmetry matter. Do not make a categorical claim about peak force without a contact-time/deformation model.

**Teaching use:** Momentum, impulse, and centre-of-mass reasoning. ★★★

## HS-08 — Hammer and nail

**Question:** Why can a hammer drive a nail into wood when a hand cannot simply push the nail in?

**Correct physics:** The hammer is accelerated before impact and carries kinetic energy and momentum. During a short impact it transfers momentum and does work on the nail/wood. A large average force requires short contact time (`F_avg = Delta p/Delta t`) or short stopping distance (`W = F_avg*d`); the peak force cannot be calculated without more information.

**Teaching use:** Energy/impulse bridge. ★★

## HS-09 — Ideal bow and arrow

**Question:** A bow has stiffness `k=200 N/m`, is drawn by `0.75 m`, and launches a `0.050 kg` arrow. Estimate the release speed.

**Correct physics:** Ideal elastic energy is `0.5*k*x^2 = 56.25 J`. If all this energy transfers to the arrow, `0.5*m*v^2=56.25 J`, so `v≈47.4 m/s`. This is an ideal upper-bound estimate because real bows, strings, vibration, and residual energy reduce the transferred fraction.

**Teaching use:** Spring energy and idealisation. ★★

## HS-10 — Anti-lock braking and rolling tyres

**Question:** Why is it desirable to keep car wheels rolling instead of locking during braking on ice?

**Correct physics:** ABS modulates brake pressure to avoid sustained wheel lock and preserve steering control. A rolling contact patch is not the same physical condition as a tyre sliding continuously. Do not assert as a universal law that static friction is always larger than kinetic friction for every real tyre and surface; tyre traction depends on slip ratio, temperature, tread, and road conditions.

**Teaching use:** Friction, braking, and model limitations. ★★★

## Placement map

| ID | Recommended chapter |
|---|---|
| HS-01 | Free fall / kinematics |
| HS-02 | Optional fluids / buoyancy |
| HS-03 | Circular motion |
| HS-04 | Newton's laws / apparent weight |
| HS-05 | Circular motion / reference frames |
| HS-06 | Work, energy and power |
| HS-07 | Momentum and collisions |
| HS-08 | Work-energy / impulse |
| HS-09 | Spring energy / launch |
| HS-10 | Friction / braking |
