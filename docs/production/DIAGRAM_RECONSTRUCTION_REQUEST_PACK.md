# Diagram reconstruction request pack — 142-question mechanics source bank

**Purpose:** Supply or reconstruct only the source-specific diagrams/graphs required by the curation register. This pack is a request list, not permission to copy protected images.

## Asset and rights rules

1. Do not trace, crop, recolour or republish a protected source diagram. Use source images only to recover the physical data; draw a new original vector figure.
2. Every asset must carry the stable source ID below, an SVG/PDF master, and a raster proof for visual inspection. Do not attach an unlabelled generic diagram to a source ID.
3. Use monochrome, crisp A4-printable lines; consistent arrowheads, angle arcs, coordinate axes and SI units. Label every relevant dimension/force/initial condition. Do not use perspective or decorative artwork.
4. For a graph, preserve every data point, segment, axis name, unit, sign and endpoint convention exactly. Never invent missing graph coordinates.
5. A BLOCKED item needs all listed geometry/data before it can be drawn. The two safety holds H-8 and I-6 must be replaced by abstract non-human physics models; do not recreate the original dangerous scenarios. R-5 is rejected as written and must not receive a publication figure unless its physical model is fundamentally repaired.

## Status key

- **BLOCKED:** Essential source geometry/graph data are absent. Supply the missing numbers or original figure for interpretation; no inferred drawing is accepted.
- **REDRAW:** The text contains enough information to produce a simple original schematic after the named assumptions are added.
- **SAFETY HOLD:** Do not reconstruct the original scenario. Replace it with a non-human abstract model.
- **REJECT:** Do not produce an illustration for the rejected statement.

## Source-specific requests

The following 79 source IDs are all rows marked `Source_Figure_Required=TRUE` in the candidate register. Full required inputs and status are mirrored in `audits/DIAGRAM_RECONSTRUCTION_REGISTER.csv`.

### A-series

- **A-2 — Train/locomotive encounter sketch.** Two parallel track centre-lines; both train lengths; initial positions/end-to-end gap; travel directions; speeds; which endpoints align at the reference event. *BLOCKED — the source's train/siding diagram geometry is essential.*
- **A-3 — Acceleration–time graph.** Time and acceleration axes, every breakpoint, constant/linear segment values, units and closed/open endpoint convention. *BLOCKED — graph data absent; do not invent points.*

### B-series

- **B-3 — Velocity–time graph.** Time and velocity axes, all coordinates/breakpoints, sign convention and units. *BLOCKED — graph data absent.*
- **B-6 — Position–time graph.** Time and position axes, all coordinates/breakpoints, reference origin and units. *BLOCKED — graph data absent.*

### D-series

- **D-3 — Velocity–time graph.** Exact source axes, units, piecewise segments and interval endpoints. *BLOCKED — graph data absent.*
- **D-4 — Source kinematics graph.** Graph type, axes, units, all plotted coordinates and interval limits. Confirm whether source is x–t, v–t or a–t. *BLOCKED — graph type/values not recoverable from text.*

### H-series

- **H-1 — Projectile entering pipe/opening.** Pipe/opening coordinates, dimensions, launch point, vertical/horizontal offsets, permitted entry region and launch direction. *BLOCKED — no unique launch-speed interval without geometry.*
- **H-2 — Horizontal launch from table edge.** Table height 1.1 m, horizontal launch point and direction, landing plane, horizontal range label and velocity arrow. *REDRAW — dimensions are in text; draw a clean original schematic.*
- **H-3 — Projectile launched from inclined ramp.** Ramp angle 20°, ramp direction, tangent/launch direction, horizontal reference and launch point. *BLOCKED — missing figure determines sign/orientation.*
- **H-4 — Projectile launched below horizontal.** Launch point, 20° downward angle from horizontal, initial speed vector, time interval and displacement axes. *REDRAW — make positive-upward convention explicit.*
- **H-5 — Projectile reaching a roof/building.** Ground launch point, 65° launch angle, 30 m/s vector, building height/roof line, 3.5 s instant and peak-height reference. *REDRAW — roof/height reference must be labelled.*
- **H-6 — Projectile and lower landing level.** Launch point and 30°/14 m/s vector; landing surface 3.5 m below launch; 1.7 s observation point. *REDRAW — geometry and axes from text.*
- **H-8 — Safety replacement only: abstract projectile/platform.** Do NOT depict a motorcycle, rider, truck or stunt. Create a non-human simulated particle and fixed target platform with new, self-contained coordinates chosen for a conventional projectile-motion exercise. *SAFETY HOLD — replace the original stunt scenario; do not reconstruct its action sequence or timing.*
- **H-9 — Projectile approaching a wall.** Launch height 1.4 m, wall 14 m horizontally away, speed vector and variable angle θ, ground and wall impact-height reference. *REDRAW — original wall/trajectory figure.*
- **H-10 — Projectile intersecting an uphill slope.** Launch angle 35°, hill starts at x=25 m, incline 20° rising in a stated direction, coordinate origin and intersection point. *REDRAW — state slope orientation and mark x and along-slope distance separately.*
- **H-11 — Projectile passing through two rings.** Both ring centre coordinates/heights, horizontal positions, ring radii if relevant, launch point and allowed clearance. *BLOCKED — ring coordinates reside in missing source image.*

### I-series

- **I-6 — Safe point-mass circular-motion schematic.** Replace physical tethered-car operation with a mathematical point mass on a circle; show only abstract radius r and speed v, no cable/track/wheel construction or operating setup. *SAFETY HOLD — do not recreate the high-speed practical tethered-car scenario.*

### K-series

- **K-1 — Two-dimensional relative-motion crossing diagram.** Two perpendicular paths/axes, directions of each moving object, intersection point, speed vectors and all relevant offsets. *BLOCKED — source directions and geometry missing.*

### L-series

- **L-1 — Three concurrent force vectors.** Common application point, three force magnitudes/directions, angle references and coordinate axes. *BLOCKED — vector directions are absent.*
- **L-2 — Two adjacent blocks on smooth surface.** m1/m2 order, contact face, two cases showing which block receives the external force, force arrow and positive direction. *REDRAW — text supports the model once block order is stated.*
- **L-4 — Block in inclined groove.** Incline angle/orientation, groove cross-section, contact normals, friction directions and acceleration/tangent direction. *BLOCKED — geometry and groove direction missing.*
- **L-5 — Two masses connected through spring/ropes.** Masses, rope paths, spring location, attachment points, pulley assumptions and which 6 N quantity is spring force/tension. *REDRAW — only after the 6 N tension assumption is confirmed.*
- **L-8 — Spacecraft with three thrusters.** Capsule centre, all three thrust-vector directions and magnitudes, coordinate axes and time interval. *BLOCKED — thruster directions are only in missing source figure.*

### M-series

- **M-1 — Pulley topology for two-block system.** Every fixed/movable pulley, rope path, rope-end attachment, support segments, block positions and positive directions. *BLOCKED — no source-specific pulley geometry.*
- **M-2 — Pulled rope-end / movable block.** Pulley count, which pulleys move with the load, free-end pull direction, supporting rope segments and block attachment. *BLOCKED — acceleration ratio depends on topology.*
- **M-3 — Three-mass pulley and incline arrangement.** Which mass sits on each surface, incline angles, all pulleys, rope paths, contact/friction surfaces and positive directions. *BLOCKED — topology/surfaces missing.*
- **M-4 — Three-mass pulley and incline arrangement (variant).** Exact surfaces, incline orientations, pulley locations, rope routing and which masses share each rope. *BLOCKED — cannot assume a standard Atwood layout.*
- **M-5 — Movable-pulley force multiplier.** Fixed/moving pulley identity, rope anchoring, number of supporting segments, applied-force direction and load attachment. *BLOCKED — mechanical advantage is diagram-dependent.*
- **M-6 — Two masses with pulley constraints.** Rope path, attachment points, block motion directions, which displacement/time data refer to each body and fixed/moving pulleys. *BLOCKED — force/tension relations depend on geometry.*
- **M-7 — Multi-pulley two-block system.** All pulleys and supports, rope paths, attached bodies, segment lengths and positive acceleration directions. *BLOCKED — no unique constraint equations.*

### N-series

- **N-1 — Multiple blocks with friction.** Block order, surface interfaces, applied forces, rope routing, μs/μk by interface and each possible relative-motion direction. *BLOCKED — essential contact geometry missing.*
- **N-2 — Blocks on an accelerated/pushed platform.** Platform mass/drive direction, block locations, contact faces, push vector, friction coefficients and friction-force arrows. *BLOCKED — platform/block relative motion unclear.*
- **N-3 — Three masses with pulley and friction.** Mass locations, surfaces, incline angles, rope routing, fixed/moving pulley count and friction coefficients on each interface. *BLOCKED — masses alone do not define the constraints.*
- **N-4 — Projectile/launch on incline with friction.** Incline orientation, launch tangent/normal, α1 reference, launch vector and contact/trajectory geometry. *BLOCKED — launch-angle sign depends on missing figure.*
- **N-5 — Relative acceleration of block and platform.** Direction of applied F in each case, platform acceleration vector, block-relative acceleration vector and axes. *BLOCKED — scalar 2 m/s² lacks vector direction.*
- **N-6 — Multi-contact friction model P(θ).** All bodies, contact surfaces, normal directions, θ definition, friction coefficients and impending/sliding directions. *BLOCKED — symbolic force model is underdefined.*
- **N-7 — Four-block pulley/friction arrangement.** Block labels and positions, all rope/pulley paths, surfaces, μk at each interface, tension segments and motion arrows. *BLOCKED — no topology in text.*
- **N-8 — Two bodies/rod and rough patch.** Rough-patch location/extent, rod length and attachment points, masses, contact sequence and travel direction. *BLOCKED — figure controls when contacts begin/end.*
- **N-9 — Plate on moving belt.** Plate orientation, belt direction, transverse push vector, contact-plane normal and friction vector. *BLOCKED — missing directional geometry.*

### O-series

- **O-1 — Conical pendulum.** String length, support height, circle radius, cone angle from vertical, mass and tension vector. *BLOCKED — geometry required to relate requested tension and angle.*
- **O-2 — Ring suspended by two strings.** Ring centre, fixed supports A/B, string lengths/angles, radius of circular motion and two tension vectors. *BLOCKED — support geometry missing.*
- **O-3 — Mass between two angled strings.** Upper/lower supports, both string angles, angle references, tension ratio labels and radial direction. *BLOCKED — tension ratio alone is insufficient.*
- **O-4 — Block moving on circular rim/groove.** Inner/outer rim contact, block's angular positions, top/bottom orientation, normal and static-friction arrows. *BLOCKED — contact constraints depend on missing drawing.*
- **O-5 — Gravitron wall/friction geometry.** Cylindrical wall, radius, θ reference from wall/radial direction, gravity direction, normal and friction arrows. *BLOCKED — angle and force directions missing.*
- **O-6 — Object inside rotating hollow sphere.** Sphere cross-section, rotation axis, θ reference, contact point, normal and static-friction directions. *BLOCKED — coordinate geometry missing.*
- **O-7 — Wheel/rim no-slip or contact interval.** Wheel radius, centre, θ0 reference, angular position and all contact-force directions. *BLOCKED — starting-angle convention missing.*

### P-series

- **P-1 — Pulley with rotating wheel and friction.** Pulley layout, rope wrap radius, block positions, rough surface and torque/linear directions. *BLOCKED — torque geometry absent.*
- **P-2 — Disk, belt and two masses.** Belt path, disk contact/wrap region, attachment of each mass to belt segment, contact surfaces and angular sign. *BLOCKED — acceleration constraints absent.*
- **P-3 — Belt/pulley and block layout.** Pulley centres, belt routing, block location, force application, directions and any friction/contact surfaces. *BLOCKED — source topology missing.*
- **P-4 — Cylinder rolling down incline.** Incline angle, cylinder type (solid/hollow), radius, rolling direction, normal/friction forces and spring/contact if shown. *BLOCKED — angle and moment-of-inertia model missing.*
- **P-5 — Spool with cord wound on inner drum.** Outer rolling radius, inner drum radius, cord tangent point/direction, centre-of-mass axis and ground contact/friction. *BLOCKED — radius of gyration is not either physical radius.*
- **P-6 — Hoop and solid cylinder on incline.** Slope angle, hoop/cylinder positions, mutual contact point, ground contacts and static/kinetic friction directions. *BLOCKED — coupled rolling/slipping constraints absent.*

### Q-series

- **Q-1 — Vehicle on 20° hill.** Slope direction, vehicle travel direction, 1200 N resistance arrow, weight component and velocity v along slope. *REDRAW — text sufficient if resistance always opposes motion.*
- **Q-2 — Mass between upper rope and lower spring.** Vertical line, rope attachment, spring below mass, 15 N tension arrow, k=900 N/m, m=4 kg and compression direction. *REDRAW — state initial static equilibrium and spring stays attached.*
- **Q-3 — Masses on vertical spring.** Spring base, initial 3 kg mass, added 5 kg mass, x=0 datum and loading event (slow/quasi-static versus sudden). *REDRAW — must resolve wording before final diagram.*
- **Q-4 — Two springs and falling block.** Both spring positions, initial and intermediate gaps, 100 mm separation/travel, block path and height datum. *BLOCKED — cannot infer spring sequence.*
- **Q-5 — Compressed spring launching a block.** Spring natural length, initial compression 0.30 m, starting position, takeoff point and the exact reference for 0.60 m maximum height. *REDRAW — height datum must be fixed.*
- **Q-6 — Block on horizontal surface with angled force.** Block, surface, θ=30° reference, 120 N arrow orientation (above/below horizontal), normal and kinetic-friction arrows. *BLOCKED — sign of vertical force component missing.*
- **Q-7 — Block on moving truck bed.** Truck direction/speed, block, 30° force arrow relative to truck, friction direction and relative/ground axes. *BLOCKED — reference frame/force orientation missing.*

### R-series

- **R-1 — Cylinder on incline connected to spring.** Slope angle, spring axis/anchor, cylinder radius and inertia model, rolling direction and extension reference. *BLOCKED — geometry and inertia data missing.*
- **R-2 — Board suspended by two cables.** Two fixed supports, equal 0.8 m cables, initial 30° above horizontal, level-board constraint, lowest position (cables vertical). *REDRAW — explicit symmetric assumptions yield 0.40 m drop.*
- **R-3 — Board supported by two rolling cylinders.** Incline angle, cylinder positions, contact points, radii/inertia models, board constraint and directions of rolling. *BLOCKED — rolling constraints missing.*
- **R-4 — Three bodies with pulley and detachment.** Rope/pulley topology, A/B/C attachment, which body is released/detaches, distances and velocity directions. *BLOCKED — post-detachment motion depends on topology.*
- **R-5 — Horizontal board on two cylinders.** Do not prepare a usable diagram until a source of motion is confirmed. If the original remains released from rest on a level surface without external drive, the motion premise is rejected. *REJECT — no driving energy in stated model.*

### S-series

- **S-1 — Two masses joined by spring on frictionless rod.** Mass order, CM origin, initial signed positions x01/x02, initial spring extension ΔL, spring axis and positive direction. *REDRAW — define axis and no external force.*
- **S-2 — Block sliding on movable wedge.** Wedge orientation and incline angle θ, floor direction, block relative travel L, horizontal axes and motion arrows. *BLOCKED — θ and slope orientation missing.*
- **S-3 — Underwater capsule and passenger.** Capsule/passenger masses, passenger 0.40 m rise and 1.8 m left-walk relative to capsule, axes and statement of vertical buoyancy/support model. *REDRAW — horizontal displacement determined; vertical requires external-force assumption.*
- **S-6 — Two masses released by compressed spring.** Mass labels, spring between them, compression ΔL, spring stiffness k, frictionless guide/support and opposite velocity arrows. *REDRAW — state no external horizontal force.*
- **S-7 — Sand falling onto moving conveyor.** Belt direction/speed 1.3 m/s, vertical incoming sand stream, mass-flow 5 kg/s and horizontal initial velocity zero. *REDRAW — label ideal motor power assumption.*

### T-series

- **T-1 — Mass contacting vertical spring.** Vertical spring, mass m, initial downward v0 at first contact, k, compression x, gravity direction and separation point. Avoid implying an attached-spring extension if it is a compression-only contact. *REDRAW — gravity/contact convention required.*
- **T-6 — Three balls on a vertical rod above ground.** Ball order, masses, initial heights, rod constraints, which ball first contacts ground and collision sequence. *BLOCKED — elastic sequence is not known.*
- **T-9 — Three-ball collision arrangement.** Approach direction of A, initial positions of B/C, contact normals, equal-mass assumptions and collision sequence. *BLOCKED — final vectors depend on geometry.*
- **T-10 — Two rotating cylinders brought into contact.** Cylinder radii/inertias/masses, initial angular velocities and signs, contact point, external-torque assumption and final common-ω condition. *BLOCKED — numerical rotation data missing.*
- **T-11 — Applied force versus time.** Time and force axes, all graph coordinates and breakpoints, sign convention and terminal time te. *BLOCKED — impulse cannot be integrated without graph.*

### U-series

- **U-1 — Stack of identical overhanging blocks.** Table edge, block length L, repeated same-direction offset d, bottom-block overhang d and positive-overhang direction. *REDRAW — centre-of-mass line and support edge must be clear.*
- **U-2 — Block/board friction equilibrium.** Masses, board support, rope/pulley routing, attachment points, μ=0.20 interface and requested distance d. *BLOCKED — force geometry missing.*
- **U-3 — Uniform board with upper roller at wall.** Board length/weight, angle, wall and floor contacts, roller location/radius and reaction directions. *BLOCKED — lever arms depend on geometry.*
- **U-4 — Board resting against roller.** Board and roller positions/radii, ground/wall supports, contact points, weight centre and all reactions. *BLOCKED — contact geometry missing.*
- **U-5 — Rod O and beam A statics assembly.** Rod/beam dimensions, joint at O, supports at A, all loads and application points, force directions and angles. *BLOCKED — equilibrium equations underdetermined.*

## Return format for supplied figure data

For each ID, send one source-specific item with:
- exact dimensions/coordinates and angle references;
- object labels/masses/radii/spring constants/friction coefficients;
- force/velocity/acceleration arrows and positive directions;
- graph data as an ordered list of (x,y) pairs if applicable;
- confirmation whether the geometry is from the original source or a proposed replacement.

A textual correction is acceptable when the data are more important than the picture. The editorial team will redraw it into the workbook's consistent original vector style and then run a separate physics/print QA pass.
