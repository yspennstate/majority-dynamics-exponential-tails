# Exponential tails for clusters and fixation in square-lattice majority dynamics

**Yitzchak Shmalo** · 29 December 2026

[Read the paper](majority-dynamics-exponential-tails.pdf) · [TeX source](majority-dynamics-exponential-tails.tex) · [Local checks](verify.py) · [Expected output](verification.txt)

Consider a site that starts with an independent Bernoulli spin and updates to the majority of its four neighbors, retaining its spin in a tie. How many sites can ever be connected to the origin by a path of ones present at one time?

The paper gives an exponential tail for that total up to any horizon, including infinity, when the initial density is below the threshold for that horizon. The constants are uniform at a fixed gap. A finite exploration determines the entire cluster history. The number of inspected sites has an exponential tail, yielding joint analyticity of the susceptibility in density and finite observation time. All fixed density derivatives converge exponentially to their infinite-time counterparts on compact subcritical intervals.

At every biased density the paper also gives exponential spatial decoupling of the trajectories and exponential upper bounds for the last flip and the number of sites ever affected by resampling one input. A separate row construction gives an exponential lower bound for disagreement with the final spin at every interior density.

## Scope

The argument uses the [threshold equality and enhancement preprint](https://github.com/yspennstate/majority-dynamics-limiting-threshold/tree/07ac37c40651530192d35d54f5ad05dc2b884d0e). The value of the limiting threshold is open. If it equals one half, the fair starting density remains outside the fixation estimate. This addresses the biased cases of [Amir and Baldasso, equation (1.9)](https://arxiv.org/pdf/1902.03349#page=5). The proofs concern asynchronous updates on the square lattice. They do not apply to a different tie rule without further argument.

## Reproduction

Use pdfLaTeX with amsart, Latin Modern, microtype, geometry and hyperref. Run the first command three times and check the log. Run the second command once with Python 3. Both work offline with the dependencies installed.

```sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error majority-dynamics-exponential-tails.tex
python -I -B verify.py
```

The deterministic checks enumerate three-by-three spin patches and the possible local diagonals at a flip. A negative control removes a required diagonal. A further check tests the protected rows of lengths 1 through 64. They also test the majority rule, the ordered diagonal update and the block geometry. The [check notes](CHECKS.md) explain the scope. The paper contains the arguments for all infinite-volume statements and the declarations on support, competing interests and AI assistance.