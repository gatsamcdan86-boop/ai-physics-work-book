# Twenty extra challenge problems supplied by the user

This is an editorial inventory of the user's twenty advanced challenge prompts. Their full original wording is reproduced in the conversation history; this document records the physical idea, required data, and inclusion decision so the next AI can reconstruct them reliably. The user wants these added where useful, but they do not want weak or under-specified questions forced into the workbook.

## X-01 — Crank-slider and energy over a cycle

A rotating flywheel of radius `r` drives a piston through a uniform connecting link BC of length L. A variable torque T maintains constant flywheel angular speed. Show the energy balance for flywheel, link and piston over one full turn without friction, then explain why lighter moving components are desirable except for the flywheel.

**Editorial note:** Distinguish stored mechanical-energy changes from work done by the external applied torque. For a truly periodic state with the same angular speed and configuration after one cycle, net stored-energy change over the cycle is zero; motor work over the cycle must be accounted for. Do not claim energy is conserved instant-by-instant for the mechanism alone while an external torque acts.

**Status:** Reconstruct with a precise system boundary and torque/work statement. Figure required.

## X-02 — Valve float in a cam-spring system

A valve-opening cam compresses a spring with stiffness 30,000 N/m and spring mass 0.08 kg. Compression varies from 0.5 cm to 1.5 cm. Estimate the maximum engine speed before the spring loses contact with the cam.

**Editorial note:** Spring stiffness and spring mass alone do not determine a unique engine speed. Cam lift profile, follower motion, effective moving mass, and acceleration requirements are missing.

**Status:** Reject as written. Reconstruct only if the cam profile and relevant moving masses are supplied.

## X-03 — Time-dependent acceleration

A particle moves in a straight line with acceleration `a(t)=C t^n`, where C is constant and n is real. Derive general position and velocity functions.

**Editorial note:** Define initial conditions and a reference time `t0>0` to handle special exponents. Treat `n=-1` and `n=-2` separately; logarithmic integrals and singularity at `t=0` must be handled carefully.

**Status:** Keep as a calculus extension after mathematical foundations. Fully specify initial conditions.

## X-04 — Vibration nodes of an arrow

An arrow oscillates in a horizontal plane; its centre of mass G and instantaneous shape are shown. Locate the nodes geometrically without equations.

**Editorial note:** A mode-shape/instantaneous-displacement diagram is essential. The centre of mass alone is not enough unless the displayed shape and physical model determine the deflection profile.

**Status:** Pending original figure and model clarification.

## X-05 — Gyroscope spin and precession

A spinning wheel with angular speed `omega_s` precesses about a vertical axis at `omega_p`; a rod of length L makes angle theta with vertical and the wheel radius is r. Find acceleration components normal to the wheel at labelled points A–D.

**Editorial note:** Requires full 3D point positions, spin/precession directions, wheel orientation, and a vector angular-velocity/angular-acceleration treatment. Do not solve with an oversimplified scalar centripetal formula.

**Status:** Advanced extension, pending complete diagram.

## X-06 — Front/rear wheel path geometry in a turn

A car turns with unequal front-wheel steering angles so both front wheels follow arcs about a common centre. Do the rear wheels follow the same arcs? What does this imply for turning close to a curb?

**Editorial note:** Distinguish same instantaneous centre from same radii. All points on a rigid vehicle follow circles about the instantaneous centre, but with different radii. This supports Ackermann geometry and off-tracking.

**Status:** Keep as a strong conceptual/mechanism problem. Needs clean top-view diagram.

## X-07 — Rotating turntable with radial slots

A horizontal turntable feeds parts through radial slots and rotates 180 degrees between the feed and basket. Given angular speed omega and outer radius R2, find inner radius R1 so the part exits into the basket. Slots are frictionless, aligned radially, and particles are assumed.

**Editorial note:** Need initial position/velocity, rotating-frame constraints, release condition, exact slot/basket geometry, and clear timing. Do not guess what the diagram shows.

**Status:** Pending original diagram and complete kinematic model.

## X-08 — Flywheel speed fluctuation

A single-piston engine flywheel rotates at average 1500 rpm and absorbs 1000 J during half a rotation. Maximum permissible speed fluctuation is ±60 rpm. Find minimum rotational inertia.

**Editorial note:** For a clearly defined kinetic-energy swing between maximum and minimum speeds, `I=2 Delta E/(omega_max^2-omega_min^2)`. Clarify that the 1000 J is the energy difference between speed extrema; otherwise operating-cycle interpretation is ambiguous.

**Status:** Keep after clarifying the energy-swing definition.

## X-09 — Aluminium extrusion and momentum flux

A punch pushes an aluminium billet of diameter D=0.10 m through a die of diameter d=0.02 m; density is 2700 kg/m³. Find the maximum punch velocity so dynamic force is no more than 5% of deformation force. The problem references a deformation-force expression that is missing from the pasted text.

**Editorial note:** Continuity and momentum flux are appropriate, but the missing constitutive/deformation force law prevents a unique numerical answer.

**Status:** Pending the exact missing expression and source figure/formula.

## X-10 — Ball on frictionless rotating merry-go-round

A child on a horizontal rotating platform gives a ball a velocity relative to the platform such that, relative to the child, it travels in a perfect circle of radius r. The platform angular speed is omega; no friction acts after release.

**Editorial note:** In the inertial frame the ball's velocity is constant. For it to appear fixed or to move on the stated circular path in the rotating frame, explicitly state the intended relative motion; initial velocity must be found from vector addition, not guessed. If the target is a ball at rest in the ground frame, then `v_rel = -Omega x r`.

**Status:** Keep after clarifying the intended trajectory relative to the child.

## X-11 — Crane lifts a pump casing

A rectangular casing of mass 200 kg is lifted by a cable from an offset point. Given dimensions a=0.4 m, b=0.6 m, offset c=0.2 m, cable length 3 m and `I_G=9 kg m²`; find maximum cable tension before and after liftoff/swinging under listed assumptions.

**Editorial note:** Requires complete geometry, attachment point, centre-of-mass location, cable path, ground contact point and precise lift-off conditions. “Approximate as a simple pendulum” must be consistent with the geometry.

**Status:** Reconstruct after full diagram and consistency check.

## X-12 — Linkage path tracing

A pinned linkage arrangement with fixed pivots O1 and O2 separated by b has equal-length coloured bars. Determine the path of endpoint P as a blue link of length b rotates.

**Editorial note:** The complete topology and all link lengths are essential; a visual linkage is the actual mathematical constraint set.

**Status:** Pending diagram; do not infer the path from prose alone.

## X-13 — Conveyor belt tension location

A belt carries aggregate up an incline; one roller is motor-driven, others are free. A weight m is suspended to tension the belt. Identify maximum belt tension.

**Editorial note:** Need belt travel direction, pulley geometry, force transfer, friction/drive model and load attachment configuration.

**Status:** Pending complete diagram and idealisation.

## X-14 — Correcting an impeller imbalance by removing an arc

A pump impeller has imbalance first moment 0.0045 kg·m. A symmetric groove 1 cm wide and 1 cm deep is removed around radius 0.15 m from steel density 7900 kg/m³. Find arc angle theta.

**Editorial note:** Use the vector first moment of the removed arc. For a thin arc symmetric about the imbalance direction, the balancing first moment uses the integral of the radial unit vector, not simply total removed mass multiplied by R. Verify the groove width/depth interpretation and whether the reported imbalance is mass-radius first moment.

**Status:** Keep as advanced rotor-balancing problem after dimensions and modelling are verified.

## X-15 — Eccentric centre of mass on lubricated mandrel

An axisymmetric container is placed over a lubricated fixed mandrel and given pure initial rotation with no initial translation. Predict the motion if its centre of mass is offset from geometric centre O.

**Editorial note:** Requires exact contact geometry, constraints, frictionless surfaces and the relation of the eccentric COM to the mandrel axis.

**Status:** Pending diagram and model.

## X-16 — Falling stream and impact weigher

A falling stream hits a plate; horizontal force sensor reading is used to infer mass flow. Speed before and after impact has equal magnitude; neglect plate friction.

**Editorial note:** Use momentum flux `F = mdot Delta v` with correct vector directions. Plate angle and incoming/outgoing velocity components are missing.

**Status:** Reconstruct only after plate geometry/angle is specified.

## X-17 — Inverted landscape in a parabolic mirror

Why is a landscape reflection in a solar Stirling-engine parabolic mirror upside down?

**Editorial note:** This is optics, not mechanics. Exclude from the mechanics core or place in a separate cross-disciplinary note.

**Status:** Reject from mechanics volume.

## X-18 — Glasses fogging when entering cold/dry winter air

Why do glasses fog when a person goes indoors and then clear again on going outside?

**Editorial note:** This is thermal physics/condensation, not mechanics.

**Status:** Reject from mechanics volume or place in another physics volume.

## X-19 — Aircraft simulating weightlessness

An aircraft follows a curved flight path at high altitude to simulate weightlessness. Explain why.

**Editorial note:** Explain the free-fall segment (approximately parabolic flight), not a generic “circular arc.” Apparent weight is zero when passengers and aircraft share the same gravitational acceleration and the support force vanishes.

**Status:** Keep as a conceptual challenge after the flight profile is clearly described.

## X-20 — Capstan friction around a pole

A rope wraps around a pole of radius 3 cm. High-side tension is 1000 N, coefficient of static friction 0.2, and the low-side tension is 1 N. Find minimum number of wraps.

**Editorial note:** Capstan relation: `T_high/T_low = exp(mu theta)`. Here theta in radians is `ln(1000)/0.2`; divide by 2pi to get turns, then round up if only complete wraps are allowed.

**Status:** Keep as an advanced friction application.

## General handling

Do not mechanically add all twenty. The user asked for the useful and challenging ones. Retain only after complete data, a correct model, independent solution, source attribution, and a non-redundancy check.
