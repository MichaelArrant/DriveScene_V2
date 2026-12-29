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

### What is CI?

Continuous integration (CI) is a software engineering practice in which changes to a shared codebase are automatically checked as they are integrated. Normally, a developer might make a change and run tests manually. With CI, pushing a relevant change to GitHub can automatically start a fresh computing environment, install the required software, and execute those same tests. GitHub records whether the checks passed or failed, so the developer can detect problems introduced by a change without having to remember to test everything manually.

The automated tests and CI serve two different purposes. A test defines a known input, an expected result, and a comparison with the actual result produced by the software. CI is the system that runs those tests automatically. For example, if a developer accidentally reverses the left/right coordinate convention in DriveScene's occupancy grid, a test with a known physical location should fail. This is called detecting a software regression: a change has broken behavior that previously worked correctly.

### How DriveScene V2 uses CI

DriveScene V2 uses GitHub Actions to run a small, CPU-only suite of 31 automated checks on selected geometry, tracking, and memory routines. When relevant source code, tests, or the workflow configuration change in a push or pull request, GitHub launches a clean environment, installs the test dependencies, runs the Python tests, and reports a pass or fail. The workflow can also be started manually. The first GitHub Actions run completed successfully.

This is separate from the computer vision research itself. CI does not train SegFormer, test a new driving dataset, or establish that the perception pipeline is accurate in every driving situation. Its purpose is to help verify that selected pieces of software continue to behave as intended when the code changes.

[View automated test runs](https://github.com/MichaelArrant/DriveScene_V2/actions/workflows/software-verification.yml).

## Run the checks locally

From the repository root, in a Python 3.10 virtual environment:

```bash
python -m pip install -r tests/requirements.txt
python -m pytest -q tests
```

[Browse the test source](../tests/).

## Scope

This is a small regression-testing suite, not a complete test of every phase. It does not train or run neural networks, download research datasets, replay driving sequences, execute CARLA, or reproduce the published benchmarks. It does not establish real-world driving safety or overall perception accuracy. The eleven research phases and their saved results remain unchanged; the original reports document their experimental validation.
