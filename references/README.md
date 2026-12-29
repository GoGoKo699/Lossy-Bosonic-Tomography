# Related work and reference guide

## Which state is being learned?

Direct access to independent copies under a moment bound is the starting point of [Mele and coauthors](https://arxiv.org/abs/2405.01431). Truncating using mean energy and retaining small amplitudes at high energy are natural there as well. Here only a fixed lossy image of the unknown state is available. Estimating the output accurately is insufficient because inversion is ill conditioned. We keep one mode fixed and resolve the leading natural logarithm of the input reconstruction cost.

[Gandhari and coauthors](https://arxiv.org/abs/2211.05149) bound the precision of continuous-variable shadow protocols with photon truncation. Our estimator also averages random matrix entries. Here the data include contributions from outside every finite cutoff. The border of the matrix and the uniform kernel tail estimate handle this difference.

[Butucea, Guţă and Artiles](https://arxiv.org/abs/math/0504058) analyze Fourier deconvolution under noisy homodyne for pointwise Wigner estimation in smoothness classes. Gaussian amplification is the common mechanism. A trace-distance target under a first moment bound calls for a physical matrix estimate and a test of whole output states. The compact packet and common mask in [the converse](../science/converse.md) give the same exponent as the reconstruction without a smoothness assumption.

## Related optical tasks

The [Wigner sign problem](https://github.com/GoGoKo699/Photon-Loss-Certification/tree/37e26c5b3702ca73c660e5d501d7baf77a66c4de) also exploits coherence between distant sectors and regularized inversion. Its decision task and the [cutoff observable problem](https://github.com/GoGoKo699/Lossy-Oscillator-Readout/tree/9299f10e9b8820f7a07c51533965f03d32dff845) each target one observable. [Pilot-assisted parity readout](https://github.com/GoGoKo699/Quantum-Pilot-Wigner-Readout/tree/1cfe250e996376eda772a4d54319a24ec353d4e0) changes the channel information available to the receiver. Here transmission is known and the answer must control every measurement through trace distance. We derive both bounds directly.

## Bibliography

| Source | Role |
|---|---|
| C. Weedbrook et al., [Gaussian Quantum Information](https://arxiv.org/abs/1110.3234v1), Rev. Mod. Phys. 84, 621 (2012) | Optical conventions in the [learning bridge](../learning/bridge.md) |
| A. A. Mele et al., [Learning quantum states of continuous variable systems](https://arxiv.org/abs/2405.01431) | Energy-limited tomography |
| Gandhari et al., [Precision Bounds on Continuous-Variable State Tomography using Classical Shadows](https://arxiv.org/abs/2211.05149) | Finite truncations and readout protocols |
| C. Butucea, M. Guţă and L. Artiles, [Minimax and adaptive estimation of the Wigner function in quantum homodyne tomography with noisy data](https://doi.org/10.1214/009053606000001488), Ann. Statist. 35, 465–494 (2007) | Noisy inverse problem |
| W. Hoeffding, [Probability inequalities for sums of bounded random variables](https://doi.org/10.1080/01621459.1963.10500830), JASA 58, 13–30 (1963) | Concentration for bounded real scores |

The comparison is selective. It identifies differences in hypotheses, targets and constants without claiming exhaustive priority.
