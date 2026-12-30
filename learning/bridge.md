# From a beam splitter to an inverse problem

Use Christian Weedbrook and colleagues, [Gaussian Quantum Information](https://arxiv.org/pdf/1110.3234v1), 14 October 2011 version. Sections II.A, II.B.2 and II.B.6 supply the phase space, displacement and beam splitter. Read II.E.1–2 for detectors and V.B for one-mode channels. The [milestones](milestones.md) start from those tools. Gaussian operations here act on unrestricted input states.

## Try the vacuum first

The review uses vacuum quadrature variance one. Divide those quadratures by $`\sqrt2`$ for our variance one half. Keep coherent amplitude unchanged. A real displacement $`u`$ translates our position by $`\sqrt2 u`$. The vacuum translates into a coherent packet of mean number $`u^2`$. This converts a cost in photons into a squared distance.

Take the characteristic function of a vacuum quadrature at ordinary frequency $`\sqrt2`$. It is $`e^{-1/2}`$. Now draw a standard heterodyne outcome from vacuum. Its two real components each have variance one half. The symplectic score at real argument one uses frequency two on the imaginary component and gives $`e^{-1}`$. That extra $`e^{-1/2}`$ remains for any input. The [Fourier identity](../science/README.md) proves this by coherent diagonals.

## Undo one beam splitter

At half transmission the field amplitude falls by $`1/\sqrt2`$. To learn the input characteristic at radius one, sample the output at radius $`\sqrt2`$. The vacuum port contributes $`e^{-1/2}`$. Heterodyne contributes another $`e^{-1}`$. A bounded observation has to be amplified by the inverse of these factors. Averages gain precision as the square root of sample size, so at radius $`r`$ the two squared amplification factors are $`e^{r^2}`$ and $`e^{3r^2}`$.

## Which radius matters?

Consider two orthogonal packets with amplitude 0.1 on the remote one. Its population costs 0.01 times the displacement energy. Deleting it changes a pure state by trace distance 0.1. At unit budget a displacement close to ten is therefore plausible. A Gaussian packet still leaks some phase information much closer to the origin. To see why the radius is sharp, follow two additional arguments.

1. [Reconstruction](../science/reconstruction.md) proves that just beyond this radius all necessary matrix kernels have negligible tails. It pays attention to which entries can have appreciable trace norm.
2. [Testing](../science/converse.md) replaces Gaussian packets by compact approximations, then adds a faint common background. The first step makes a genuine empty strip. The second turns a bound on amplitudes into a bound on discrimination with many copies.

The detector calculation predicts the constants. These two arguments make them minimax constants.

## When transmission changes on every shot

Choose transmissions one and one half with equal probabilities. At large Fourier radius compare inverting each shot with giving more weight to better transmissions. Which estimator has the smaller second moment?

[Work through the argument](../science/observed-fading.md) · [Check a finite case](../verification/check_observed_fading.py)
