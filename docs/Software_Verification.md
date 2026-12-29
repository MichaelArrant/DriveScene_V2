# Software verification and automated testing

[Back to research documentation](README.md)

DriveScene V2 separates **software verification** from **experimental validation**. The research phases evaluate perception performance on data; the automated software tests check whether selected underlying mathematical and engineering routines behave as intended on controlled inputs.

For example, a 0.5 m occupancy grid should map a point 2 m ahead and 1 m to the left into row 4, column 52 under the project's coordinate convention. A test supplies that known input, runs the original implementation, and compares its output against the independently calculated answer. A change that reverses the lateral axis should fail this check.

## What is checked

| Research area | Software checks |
| --- | --- |
| Phase 1 — lane geometry | Row sampling, line intersections, multiple crossings and missing intersections |
| Phase 3 — occupancy grid | Cell dimensions, coordinate orientation, boundary handling, default unknown state and cell-center round trips |
| Phase 4 — tracking | Known box overlap (IoU), constant-velocity and Kalman updates, existing synthetic cases for the original experimental tracker and diagnostic metrics |
| Phase 5 — persistent actor memory | Existing synthetic memory cases, observation versus hypothesis, remembered position and expiration |
| Phase 9 — CARLA camera geometry | Camera calibration, known projection/back-projection, invalid depths and coordinate-system conversion |

The test suite combines new deterministic cases with existing synthetic checks from the committed research code. It does not modify the original implementations.

## Continuous integration (CI)

[View automated test runs](https://github.com/MichaelArrant/DriveScene_V2/actions/workflows/software-verification.yml).

GitHub Actions runs the CPU-only suite automatically when relevant V2 source code, tests or the workflow change in a push or pull request. It can also be launched manually. A failing assertion produces a failed workflow, making a software regression visible independently of the research metrics.

## Run the checks locally

From the repository root, in a Python 3.10 virtual environment:

```bash
python -m pip install -r tests/requirements.txt
python -m pytest -q tests
```

[Browse the test source](../tests/).

## Scope

This is a small regression-testing suite, not a complete test of every phase. It does not train or run neural networks, download research datasets, replay driving sequences, execute CARLA, or reproduce the published benchmarks. It does not establish real-world driving safety or overall perception accuracy. The eleven research phases and their saved results remain unchanged; the original reports document their experimental validation.
