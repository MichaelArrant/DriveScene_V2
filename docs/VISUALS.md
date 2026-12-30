# DriveScene V2 — Visual demonstrations

Representative **archived research outputs and verified viewing copies**, not new benchmark experiments or evidence of road readiness. The featured walkthroughs explain how to read individual images; the existing archived collections remain accessible. Phase 1 now includes 15 selectable examples with separately replayed model outputs. Better and worse cases are retained. Open any phase overview to find its study guide, visual demonstrations, and supporting research evidence.

## Phase concept previews

These illustrated covers explain the purpose of each completed phase at a glance. **They are concept art, not experimental outputs.** Click the concept cover or **Phase Overview** to start with the research objective, methods, findings, and limitations, then follow the links to the study guide and visual demonstrations.

### Phases 1–8 — Develop the perception components

The first eight phases build and evaluate components that turn camera images into a scene representation, including road semantics, depth, occupancy, object tracking, motion and forecast uncertainty.

<table>
<tr>
<td align="center" width="33%"><a href="phases/phase-01/README.md"><img src="phases/phase-01/visuals/concept-cover.jpg" width="280" alt="Phase 1 concept: Semantic perception"></a><br><b>Phase 1 — Semantic perception</b><br>Where does the road end, and where are the lane markings?<br><a href="phases/phase-01/README.md">Phase Overview</a></td>
<td align="center" width="33%"><a href="phases/phase-02/README.md"><img src="phases/phase-02/visuals/concept-cover.jpg" width="280" alt="Phase 2 concept: Metric geometry and depth"></a><br><b>Phase 2 — Metric geometry and depth</b><br>How far away is the truck ahead?<br><a href="phases/phase-02/README.md">Phase Overview</a></td>
<td align="center" width="33%"><a href="phases/phase-03/README.md"><img src="phases/phase-03/visuals/concept-cover.jpg" width="158" alt="Phase 3 concept: Occupancy evidence"></a><br><b>Phase 3 — Occupancy evidence</b><br>Is that gap really clear, or is the camera missing something?<br><a href="phases/phase-03/README.md">Phase Overview</a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="phases/phase-04/README.md"><img src="phases/phase-04/visuals/concept-cover.jpg" width="280" alt="Phase 4 concept: Temporal object tracking"></a><br><b>Phase 4 — Temporal object tracking</b><br>Is that still the same car?<br><a href="phases/phase-04/README.md">Phase Overview</a></td>
<td align="center" width="33%"><a href="phases/phase-05/README.md"><img src="phases/phase-05/visuals/concept-cover.jpg" width="280" alt="Phase 5 concept: Persistent state"></a><br><b>Phase 5 — Persistent state</b><br>What happens when a car disappears from view?<br><a href="phases/phase-05/README.md">Phase Overview</a></td>
<td align="center" width="33%"><a href="phases/phase-06/README.md"><img src="phases/phase-06/visuals/concept-cover.jpg" width="280" alt="Phase 6 concept: Causal velocity"></a><br><b>Phase 6 — Causal velocity</b><br>Is the other car moving, or are we driving past it?<br><a href="phases/phase-06/README.md">Phase Overview</a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="phases/phase-07/README.md"><img src="phases/phase-07/visuals/concept-cover.jpg" width="280" alt="Phase 7 concept: Future trajectories"></a><br><b>Phase 7 — Future trajectories</b><br>Where will the car ahead be in three seconds?<br><a href="phases/phase-07/README.md">Phase Overview</a></td>
<td align="center" width="33%"><a href="phases/phase-08/README.md"><img src="phases/phase-08/visuals/concept-cover.jpg" width="280" alt="Phase 8 concept: Uncertainty regions"></a><br><b>Phase 8 — Uncertainty regions</b><br>How far might the car ahead stray from its predicted path?<br><a href="phases/phase-08/README.md">Phase Overview</a></td>
<td></td>
</tr>
</table>

### Phases 9–10 — Evaluate the developed components in new environments

These phases build directly on the methods developed in Phases 1–8, rather than starting over. Phase 9 tests the earlier components in controlled CARLA simulation with simulator-derived references. Phase 10 applies them to separate real-vehicle camera recordings and investigates measurement validity, forecasting and computation; independent annotation-backed diagnostics use a separate nuScenes cohort. Testing previously developed methods on different data and conditions is called *transfer*.

<table>
<tr>
<td align="center" width="50%"><a href="phases/phase-09/README.md"><img src="phases/phase-09/visuals/concept-cover.jpg" width="280" alt="Phase 9 concept: CARLA simulation transfer"></a><br><b>Phase 9 — Controlled simulation evaluation</b><br>What fails first when we test the system in a driving simulator?<br><a href="phases/phase-09/README.md">Phase Overview</a></td>
<td align="center" width="50%"><a href="phases/phase-10/README.md"><img src="phases/phase-10/visuals/concept-cover.jpg" width="280" alt="Phase 10 concept: Real-world transfer diagnostics"></a><br><b>Phase 10 — Real-world camera evaluation</b><br>It looks convincing. How can we tell what the camera missed?<br><a href="phases/phase-10/README.md">Phase Overview</a></td>
</tr>
</table>

### Phase 11 — Audit and synthesize the evidence

Review the previous experiments, identify and investigate failure cases, verify metrics, and consolidate the supported research conclusions.

<table>
<tr>
<td align="center" width="100%"><a href="phases/phase-11/README.md"><img src="phases/phase-11/visuals/concept-cover.jpg" width="280" alt="Phase 11 concept: Cross-phase evidence synthesis"></a><br><b>Phase 11 — Cross-phase evidence synthesis</b><br>Which conclusions hold up when we check the evidence?<br><a href="phases/phase-11/README.md">Phase Overview</a></td>
</tr>
</table>
