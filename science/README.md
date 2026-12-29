# Recovering the input from attenuated light

A small amplitude at high photon number spends little mean energy. A measurement that misses its phase can still make a first-order error in the state. How many repetitions let us recover even this information?

## Statistical experiment

Let $`b`$ annihilate one photon, $`n=b^\dagger b`$, and $`\rho`$ be any density operator of one mode with $`\mathrm{Tr}(n\rho)\le E`$, for fixed $`E\gt0`$. Each independent preparation passes once through the same calibrated vacuum beam splitter of power transmission $`0\lt\eta\lt1`$. The reflected output is inaccessible. There is a shared ideal phase convention. No input preprocessing is available.

For each receiver let $`N(\epsilon)`$ be the least number of outputs needed to return a density matrix within half trace norm $`\epsilon`$ of the **input** with probability at least 2/3 for every allowed state. Allow arbitrary classical processing and continuous outcomes. We compare arbitrary joint measurements, separate ideal homodyne with chosen phases, and the fixed standard heterodyne POVM directly on each output. All samples count. Processing time and equipment precision are outside the resource bound.

## Sharp limit

As $`\epsilon\to0`$ with the model fixed,

```math
\lim\frac{\epsilon^2\ln N(\epsilon)}{E}
=\begin{cases}
 (1-\eta)/\eta & \text{joint or homodyne},\\
 (2-\eta)/\eta & \text{heterodyne}.
\end{cases}
```

The second line extends to unit transmission. The proof works at any fixed confidence strictly between one half and one. At zero transmission all outputs are identical. At zero energy the input is vacuum. No uniform limit as the loss vanishes is asserted.

The [construction](reconstruction.md) needs accurate data out to a radius slightly larger than $`\sqrt E/\epsilon`$. The [testing bound](converse.md) hides an observable relative sign just inside that radius. The two mechanisms identify the same scale without assuming a hard cutoff or regularity of the input Wigner function.

## What the detector sees

Write $`z=u+iv`$, $`q=(b+b^\dagger)/\sqrt2`$ and $`p=(b-b^\dagger)/(i\sqrt2)`$. Define

```math
D(z)=e^{zb^\dagger-\bar z b}
=e^{i\sqrt2(vq-up)},\qquad
\chi_A(z)=\mathrm{Tr}(A D(z)).
```

In the position representation the displacement acts on a wave function by

```math
[D(z)g](x)=e^{i\sqrt2 v(x-u/\sqrt2)}g(x-\sqrt2 u).
```

Thus for a smooth rapidly decreasing kernel,

```math
\chi_A(u+iv)=\int_{\mathbb R}
 A(t-u/\sqrt2,t+u/\sqrt2)e^{i\sqrt2 vt}\,dt.
```

One-dimensional Fourier Plancherel and the Jacobian give the isometry

```math
\mathrm{Tr}(A^\dagger B)=
\int\overline{\chi_A(z)}\chi_B(z)\,\frac{d^2 z}{\pi}.
```

Extend by density to Hilbert–Schmidt operators. Trace-class approximation in trace norm by finite Fock matrices gives the same characteristic functions, by uniform convergence of their traces against unitaries.

A beam splitter mixes the annihilator linearly with an independent vacuum mode. The two corresponding displacements commute across modes. Taking the vacuum expectation in the second gives the output characteristic at $`w`$,

```math
\chi_{\rm out}(w)=
\chi_\rho(\sqrt\eta\, w)e^{-(1-\eta)|w|^2/2}.
```

Set $`w=z/\sqrt\eta`$. Homodyne measures the quadrature along $`(v,-u)/|z|`$. If its outcome is $`X`$, the score $`e^{i\sqrt2 |w|X}`$ has expectation $`\chi_{\rm out}(w)`$. At zero use score one.

Heterodyne has outcome density $`Q(\alpha)=\langle\alpha|\rho_{\rm out}|\alpha\rangle/\pi`$ against area. Its score $`e^{w\bar\alpha-\bar w\alpha}`$ has expectation $`\chi_{\rm out}(w)e^{-|w|^2/2}`$. To see the extra factor, evaluate the Fourier integral of the POVM in a coherent state of amplitude $`\beta`$. The density is a unit complex Gaussian centered at $`\beta`$, giving $`e^{w\bar\beta-\bar w\beta-|w|^2}`$. The claimed operator has the same expectation. Coherent diagonals determine bounded operators by extracting the power series coefficients after multiplication by $`e^{|\beta|^2}`$.

Both scores therefore have modulus one and mean $`\chi_\rho(z)e^{-a|z|^2/2}`$, where $`a`$ is the corresponding constant in the theorem. The joint lower bound will work on the output density operators themselves. The heterodyne lower bound uses the entire classical record. Choosing the measurement direction for each sampled Fourier point avoids paying the extra vacuum factor for a simultaneous measurement of both coordinates.
