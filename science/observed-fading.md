# When transmission changes on every shot

Keep the [one-mode input, mean energy budget and trace-distance criterion](README.md). On each preparation the optical channel draws an independent loss parameter $`T=(1-\eta)/\eta\in[0,1]`$ from a known fixed distribution independent of the state. The receiver sees its **exact classical value** and the transmitted light. Every preparation counts. The receiver can choose the homodyne data processing using the tag, or store all outputs and tags for a joint measurement.

Set $`L(x)=\mathbb E e^{-xT}`$ and $`H(x)=-\ln L(x)`$. Let $`X=E/\epsilon^2`$ with fixed $`E\gt0`$. For any fixed $`0\lt c\lt1/4`$, both joint and separate homodyne copy costs satisfy

```math
H\!\left((\sqrt{(1-c)X}-\sqrt2 B_c)^2\right)-O_c(\ln X)
\ \le\ \ln N\ \le\
H\!\left((1+c)^2\lceil(1+c)X\rceil\right)+O_c(\ln X),
```

where $`B_c`$ is the fixed packet radius used below. For direct heterodyne replace $`H(x)`$ by $`x+H(2x)`$. If $`H(X)/\ln X\to\infty`$, joint and homodyne therefore both obey $`\ln N\sim H(X)`$. Indeed $`H`$ is increasing and concave by Hölder with $`H(0)=0`$, so changing its argument by a relative amount $`O(c)`$ changes its value by at most that fraction up to vanishing terms. The heterodyne equivalent always holds with the stated replacement.

## Weight data by their information

Use the [disk reconstruction](reconstruction.md), including its two index cutoffs and physical matrix fit. Let $`z`$ be the sampled Fourier point, $`x=|z|^2`$ and $`Y`$ the unit-modulus quadrature score evaluated at the calibrated scale $`z/\sqrt\eta`$. Given $`T`$ and $`z`$ its mean is $`\chi_\rho(z)e^{-Tx/2}`$. Instead of inverting the attenuation separately on each shot, use

```math
U=\frac{e^{-Tx/2}Y}{L(x)},\qquad
\mathbb E[U\mid z]=\chi_\rho(z),\qquad
\mathbb E[|U|^2\mid z]=1/L(x).
```

Among linear weights $`a(T)Y`$ satisfying $`\mathbb E[a(T)e^{-Tx/2}]=1`$, Cauchy–Schwarz gives the same minimum second moment. Attenuated records get less weight at large radii.

Take $`R^2=(1+c)^2\lceil(1+c)X\rceil`$. The entry estimator $`R^2 U\overline{\langle k|D(z)|j\rangle}`$ has second moment at most $`R^4/L(R^2)`$ by unitarity. Chebyshev at entry tolerance $`\epsilon^7/2`$ and a union bound over polynomially many entries cost at most a polynomial in $`X`$ times $`1/L(R^2)`$ at fixed confidence. The disk tail and trace error of the fit depend only on the input and cutoffs, so the same proof gives the desired upper bound. For heterodyne the attenuation in the conditional mean is $`e^{-(1+2T)x/2}`$, giving the replacement $`L(x)\mapsto e^{-x}L(2x)`$.

## Give the loss record to the optimal detector

Take the two [compact-packet inputs with common polynomial background](converse.md) using $`L_{\rm shift}=(1-c)X`$ and a centered packet supported on $`[-B_c,B_c]`$. Their trace distance exceeds $`2\epsilon`$. Their characteristic difference vanishes for $`|\mathrm{Re}\,z|\lt r=\sqrt{L_{\rm shift}}-\sqrt2 B_c`$. For each fixed tag $`t`$ the conditional output chi-square divergence satisfies

```math
\chi_t^2\le C_c(1+X)^m e^{-t r^2}.
```

Uniformity is essential. The transformed difference is $`F(\sqrt\eta\,w)e^{-(1-\eta)|w|^2/2}`$. Differentiating produces only bounded coefficients times fixed powers of $`w`$ and derivatives of $`F`$ because $`1/2\le\eta\le1`$. On its support the squared Gaussian is at most $`e^{-t r^2}`$. Rescaling the remaining polynomially weighted integrals costs bounded factors even at $`t=0`$. The attenuated common background dominates $`\epsilon^3\eta^3(1+n)^{-4}/Z`$ with $`Z=\sum_{j\ge0}(1+j)^{-4}`$, so converting the weighted norm to chi-square costs only another polynomial. The direct heterodyne calculation has $`1+2t`$ in the exponent.

With the classical tag available, $`1+\chi^2`$ is the average of $`1+\chi_t^2`$ because both hypotheses have the same tag law. To avoid any assumption of finitely many tags, condition on the entire sequence. Tensorization gives the product of the conditional factors. Apply Cauchy–Schwarz to the average of the resulting square-root bound on trace distance. Independence gives

```math
\mathrm{TV}_{\rm test}\le
\tfrac12\sqrt{(1+\mathbb E\chi_T^2)^N-1}.
```

Here the left side is the largest total variation achieved by any measurement including tag-dependent joint processing. Uniform reconstruction with confidence $`2/3`$ requires at least $`1/3`$ by the disjoint error balls. This proves the lower bound.

## Rare high-transmission shots

For $`0\lt t\le1`$ consider $`\Pr(T\le t)=\exp[-\lambda(t^{-p}-1)]`$ with fixed $`p,\lambda\gt0`$. At large $`x`$ the minimum of $`t x+\lambda t^{-p}`$ occurs at $`t_*=(p\lambda/x)^{1/(p+1)}`$. Restricting the expectation to $`T\le t_*`$ gives $`L(x)\ge e^{-xt_*}\Pr(T\le t_*)`$. Integration by parts gives $`L(x)=e^{-x}+x\int_0^1 e^{-xt}\Pr(T\le t)\,dt`$, losing at most a polynomial against this bound. Consequently

```math
\ln N_{\rm hom}\sim\ln N_{\rm joint}\sim
(1+p)p^{-p/(1+p)}\lambda^{1/(p+1)}
(E/\epsilon^2)^{p/(p+1)}.
```

At $`p=\lambda=1`$ this is $`2\sqrt E/\epsilon`$. Heterodyne retains leading cost $`E/\epsilon^2`$ in the logarithm. A constant tag recovers the calibrated fixed-loss coefficients. A positive atom at perfect transmission makes $`H`$ bounded, where the sandwich alone does not determine the polynomial sample cost.

[Butucea, Guţă and Artiles](https://arxiv.org/abs/math/0504058) analyze noisy homodyne inversion for pointwise Wigner estimation. [Mele et al.](https://arxiv.org/abs/2405.01431) give the direct energy-limited learning context. The calculation here concerns trace distance for the input state with observed varying loss. Inferring an unobserved tag, using noisy pilots or allowing source preprocessing requires a separate analysis.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_observed_fading.py) with `python3 verification/check_observed_fading.py`. Its final line ends in `OK`. The calculation tests two tag values and integrates one example of the fading law. Joint optimality follows from the masked packet test.

[Learning route](../learning/bridge.md) · [Project overview](../README.md)
