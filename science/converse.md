# Hiding a sign from a collective detector

The [upper bound](reconstruction.md) spends almost all its exponential cost near the edge of a disk. For the matching lower bound we need two inputs far apart whose difference vanishes on nearly that entire disk. Small Gaussian tails at the wrong frequencies would alter the leading exponent.

## Translate a compact packet

Fix $`0\lt c\lt1/4`$. Choose a normalized real even smooth compactly supported wave function $`\phi`$ of mean photon number $`E_0\lt cE/4`$. Multiply the vacuum by rescaled smooth even cutoffs equal to one on growing intervals, then normalize. The functions, first derivatives and position-weighted functions converge in square norm by Gaussian decay. This proves the assertion using $`2n=p^2+q^2-1`$.

Set

```math
L=(1-c)E/\epsilon^2,\quad
\psi=D(\sqrt L)\phi,\quad h=(1+c/4)\epsilon.
```

The centers are separated by $`\sqrt{2L}`$ in position. For small error the supports are disjoint. The number operator is a local differential operator, so its cross element also vanishes. Evenness gives translated mean $`E_0+L`$. The two normalized vectors

```math
g_\pm=\sqrt{1-h^2}\,\phi\pm h\psi
```

therefore cost $`E_0+h^2 L`$, strictly below $`E`$ with fixed slack since $`(1-c)(1+c/4)^2\le 1-c/2`$.

Add a **common** background of weight $`s=\epsilon^3`$. Write

```math
M=(1+n)^{-4}/Z,\quad Z=\sum_{j\ge0}(1+j)^{-4},
```

```math
\rho_\pm=(1-s)|g_\pm\rangle\langle g_\pm|+sM.
```

This background has finite mean. Both inputs remain admissible. Half the trace norm of their difference is $`2(1-s)h\sqrt{1-h^2}\gt2\epsilon`$. Their difference consists only of the two cross operators with a common scalar.

Let $`F=\chi_{\rho_+-\rho_-}`$. From the [position shift](README.md#what-the-detector-sees), if the support of $`\phi`$ lies in $`[-B,B]`$, both cross overlaps vanish in the open strip

```math
|\mathrm{Re}\,z|\lt\sqrt L-\sqrt2 B=:r.
```

The same holds for every derivative. For each fixed degree and order the polynomially weighted derivatives of $`F`$ have square norms bounded by a polynomial in $`1+L`$. Indeed each cross kernel is a product of two fixed smooth compact functions with one translated argument. The kernel formula for $`\chi`$ applies a linear change of variables and a partial Fourier transform. A derivative or coordinate multiplication becomes a fixed linear combination of such operations on the kernel. Translating back contributes at most a polynomial factor. Constants can depend on the fixed packet.

## From Fourier decay to weighted norms

Let $`A`$ be the difference of the two output operators, or $`f`$ the difference of the two heterodyne densities. Their respective transforms at $`w`$ are

```math
F(\sqrt\eta\,w)e^{-a\eta|w|^2/2}
```

with the [respective constants](README.md#sharp-limit). In any fixed polynomially weighted derivative norm squared the last display is bounded by

```math
C(1+L)^m e^{-a r^2}.
```

Indeed Leibniz differentiation leaves the Gaussian times polynomials and derivatives of the scaled input difference. Extract the maximum Gaussian on their support before integrating. All estimates below allow the constants and polynomial degree to increase.

In the operator case the transform is Schwartz. By the kernel formula so is the output difference kernel. Right multiplication by $`(1+n)^2`$ on a dense Schwartz core applies the squared second-order oscillator operator to its second coordinate. The same coordinate and Fourier rules followed by Plancherel now bound

```math
\|A(1+n)^2\|_{\rm HS}^2\le C(1+L)^m e^{-a r^2}.
```

In the classical case ordinary Fourier Plancherel, with the fixed rotation and scale in the score, gives the same type of bound on

```math
\int |f(\alpha)|^2 (1+|\alpha|^2)^4\,d^2\alpha.
```

Controlling an unweighted absolute error alone could lose a factor of two in the exponent when taking many copies.

## Why the background works

Let $`\sigma`$ denote the minus output and $`\tau`$ the plus output. For every output number $`k`$ the weights

```math
p_j=\eta\binom jk\eta^k(1-\eta)^{j-k},
\qquad j\ge k
```

sum to one and have mean $`\mathbb E(j+1)=(k+1)/\eta`$, by the negative binomial series. The binomial thinning probabilities are $`p_j/\eta`$, obtained by expanding the beam splitter action on a number state with the other input vacuum. Jensen's inequality applied to $`(1+j)^{-4}`$ yields the operator bound

```math
\sigma\ge d(1+n)^{-4},\qquad d=s\eta^3/Z.
```

It suffices that the attenuated background is diagonal. The rest is positive and need not commute with it. The minus density under heterodyne is correspondingly bounded below by $`d(1+|\alpha|^2)^{-4}/\pi`$ by Jensen under the coherent state's Poisson law. Consequently the classical chi-square divergence is bounded by the weighted integral above times $`\pi/d`$.

For the quantum case put $`S=(1+n)^{-2}`$. The inequality $`d S^2\le\sigma`$ gives $`\|Sx\|\le d^{-1/2}\|\sqrt\sigma x\|`$. Thus the map taking $`\sqrt\sigma x`$ to $`Sx`$ extends by continuity to a bounded operator on the full space, since $`\sigma`$ is faithful. Factor $`A\sigma^{-1/2}`$ on that dense range through this map and the Hilbert–Schmidt extension of $`A S^{-1}`$. This avoids treating the inverse as bounded. In particular

```math
\chi^2(\tau,\sigma):=\|A\sigma^{-1/2}\|_{\rm HS}^2
\le d^{-1}\|A(1+n)^2\|_{\rm HS}^2.
```

## Tensorize before converting to error

Expanding the squared Hilbert–Schmidt norm gives $`1+\chi^2=\|\tau\sigma^{-1/2}\|_{\rm HS}^2`$ since the cross term uses $`\mathrm{Tr}(A)=0`$. This quantity multiplies for products, as is also immediate in an eigenbasis of the faithful denominator. The trace norm of the difference is at most $`\sqrt{\chi^2}`$ by factoring out $`\sqrt\sigma`$ on the right and using Schatten Cauchy–Schwarz. The same statements for densities follow by integration.

In either experiment, one-copy divergence is at most a polynomial in $`1+L`$ times $`e^{-a r^2}`$. If an estimator succeeded uniformly, choosing the nearer input would discriminate the two with success at least 2/3 because their error balls are disjoint. Thus product trace distance or total variation is at least 1/3. This forces $`(1+\chi^2)^N\ge 1+4/9`$ and hence

```math
\ln N\ge a(\sqrt L-\sqrt2 B)^2-O(\ln(1+L)).
```

First take the small-error limit with fixed packet, then decrease $`c`$ to zero. This proves the [sharp coefficients](README.md#sharp-limit). The common polynomial background was cheap in mean energy, yet it made a quadratic comparison possible even in the nearly empty high-number sector.
