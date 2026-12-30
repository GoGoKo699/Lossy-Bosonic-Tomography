# What does optical loss cost in state tomography?

**A single quadrature measurement per copy reaches the best possible leading copy cost, even against a detector that stores all the light and measures it jointly.** At 50% transmission the standard simultaneous readout of both quadratures triples the leading logarithm of the copy count.

The source emits an arbitrary single-mode state with mean photon number at most $`E`$. We see only independent outputs of calibrated vacuum loss. How many copies $`N`$ does it take to reconstruct the **input** to trace distance $`\epsilon`$ with confidence 2/3?

| Receiver | Leading term of ln N at half transmission |
|---|---|
| Arbitrary joint measurement | $`E/\epsilon^2`$ |
| Homodyne with chosen phases | $`E/\epsilon^2`$ |
| Direct heterodyne on each copy | $`3E/\epsilon^2`$ |

For fixed $`0\lt\eta\lt1`$ and fixed positive energy budget, the [sharp small-error law](science/README.md) is

```math
\ln N\sim\frac E{\epsilon^2}
\begin{cases}
 (1-\eta)/\eta & \text{joint or homodyne},\\
 (2-\eta)/\eta & \text{heterodyne}.
\end{cases}
```

## Where the exponent comes from

A component of amplitude about $`\epsilon`$ can sit about $`E/\epsilon^2`$ photon levels above the vacuum. Its population is tiny. Its relative phase still matters at the requested accuracy.

- [Reconstruction](science/reconstruction.md) keeps those coherences while skipping a whole square of expensive high-number entries. Homodyne measures whichever Fourier direction the reconstruction needs.
- [Converse](science/converse.md) hides the relative sign of two separated wave packets. Adding the same faint light to both candidates controls rare events in a many-copy test.
- [Reading bridge](learning/bridge.md) works from a vacuum beam splitter to the two detector costs. The [30 milestones](learning/milestones.md) connect this experiment to the proofs.
- [Related work and sources](references/README.md) separate the full-state question from estimating a Wigner value or learning a state with a fixed cutoff. [Reader guide](llms.txt) maps the results.

These asymptotic equivalents concern natural logarithms. They give neither finite-error ratios of copy counts nor an efficient computation guarantee. Ideal phase calibration and real-valued measurements are assumed. General optical preprocessing before heterodyne changes that receiver class.

## When transmission changes on every shot

If the receiver learns each transmission, a Laplace transform of the loss law controls reconstruction. One example changes the leading logarithm of the homodyne copy cost from order $`1/\epsilon^2`$ to order $`1/\epsilon`$. [Proof and example](science/observed-fading.md)

## Reproduce the checks

Run `python3 verification/check.py` from the repository root with Python 3.10 or later. The [verification guide](verification/README.md) explains the kernel, packet, background and product checks and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
