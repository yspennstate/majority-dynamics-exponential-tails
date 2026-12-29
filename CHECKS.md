# Verification and claim limits

## Finite tests

The Python program uses no third-party packages or network access. It enumerates all 512 assignments of the center and its eight surrounding sites. In 160 assignments the center flips. In an alternating incident square the first flip requires the diagonal between the center's two immediate neighbors in that square. For every other square the enumeration allows either diagonal or none. This deliberately includes configurations that might never arise in an actual history.

For all 5,120 resulting local graphs the program checks that any two neighbors of the center of the same color connect without using the center before its flip. The graph includes the usual four-neighbor edges and the selected diagonals. It also checks that an alternating square cannot be created by the update and that at least two disagreeing edges disappear on balance.

A negative control removes all the diagonals from a patch where rerouting requires one. The resulting failure is expected. The script also checks stability, spin counts and every possible active front for each row length from 1 to 64. The proof in the paper covers all lengths.

The independent five-input test covers all 1,024 pairs of updates, including 243 ordered pairs and 256 pairs separating a one output from a zero output in the specified order. The eight ordered corner checks examine the last update in the diagonal comparison under one specified orientation. Rotation covers the other orientation. The program checks arithmetic for the chosen margins, residue classes and winding strips. The small-scale margin loop is a regression test. The paper gives the inequalities for every scale.

## Mathematical dependencies

* Sections 2 to 5 use the fixed-time percolation results and the comparison theorem cited there. The torus input, label invariant, and equality of the limiting thresholds come from the linked earlier preprint.
* Section 6 uses a box with all exterior spins one. After exposing a local enhanced path, at most eight additional marked spins pin its two endpoints in a sprinkled configuration. The disjointness argument uses only the smaller test boxes. The enlarged boxes certify the history and are allowed to overlap.
* The analytic argument fixes the scale before reading the inputs. Its change of measure counts each site once, even where the queried boxes overlap. For a finite horizon the absolute clock measure normalizes to a Poisson process of intensity equal to the modulus of the complex time. The resulting expectation bound uses the geometric estimate at the normalized real parameters.
* Section 7 enumerates deterministic initial label candidates before bounding their absorption times. Conditioning the clocks on a random label would require extra justification.
* No finite computation verifies the analytic or infinite-volume conclusions. Technical readings by AI systems are internal checks.