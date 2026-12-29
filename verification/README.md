# Reproduction

Use Python 3.10 or later with its standard library. From the repository root run `python3 verification/check.py`. All inputs are fixed. A failed inequality raises an exception.

- The code attenuates a vacuum and two-photon superposition with imaginary coherence using the binomial Kraus map at transmission one half. It integrates the two compensated characteristic functions with eight angles and Simpson quadrature on squared radius zero through 40. Both recover the signed imaginary entry to about 2.6 parts in a billion in absolute error. An index swap reverses its sign. Separate tests compare 135 displacement entries against the [tail envelope](../science/reconstruction.md).
- A smooth bump multiplying the ground state gives mean number about 0.0008644 before translation. Position supports have a gap about 19.62 after translation. The script checks the energy and separation margins for unit budget, error 0.04 and slack 0.2. The mask mean is below one since the sum of inverse cubes is less than two and the normalization exceeds one.
- Sixty-four negative binomial columns test normalization, mean and the [background lower bound](../science/converse.md) with minimum ratio 1. An explicit noncommuting pair verifies multiplication through four copies. Expect the last line to end in `product tests passed`.

These calculations use exact model expectations followed by floating-point quadrature or finite sums. They test phase signs, normalizations and individual inequalities. They do not simulate an exponentially large experiment or establish the uniform estimates.
