# Reconstruct only what matters

Use the [experiment and Fourier conventions](README.md). Fix a slack $`0\lt c\lt1/4`$. Choose the number cutoff, inner index cutoff and sampling radius by

```math
D=\lceil(1+c)E/\epsilon^2\rceil,\quad
K=\lceil\epsilon^{-7/5}\rceil,\quad R=(1+c)\sqrt D .
```

Here $`D`$ without an argument denotes a number cutoff. The distinction between the two cutoffs is essential. A low population in the outer sector makes that diagonal block negligible. It can still support large coherences with the inner sector.

## Retain the cross terms

Let $`P`$ project onto numbers zero through $`D`$, and write $`B=P\rho P`$. Its trace $`t`$ is at least $`1-E/(D+1)`$ by Markov's inequality. Project and normalize a purification of the input. Its overlap with the initial purification is $`\sqrt t`$. Partial trace contracts trace distance, so the normalized truncation has error at most $`\sqrt{1-t}`$, below $`\epsilon/\sqrt{1+c}`$. Removing numbers above the mean cannot raise the conditional mean.

Estimate only entries $`B_{jk}`$ with $`k\le K`$ and $`j\le D`$, and their adjoints, to absolute tolerance $`\delta=\epsilon^7`$. Fit a positive semidefinite matrix $`C`$ on the truncated space with trace in $`[1-E/(D+1),1]`$, mean constraint $`\mathrm{Tr}(n C)\le E\,\mathrm{Tr}(C)`$ and all measured entries within that tolerance. Use any fixed measurable tie rule, for example minimum Frobenius norm. On infeasibility output vacuum. On simultaneous accuracy the true block is feasible.

On the measured entries the difference has Frobenius norm at most $`2(D+1)\delta`$. Its trace norm is thus at most $`2(D+1)^{3/2}\delta`$. Each of the two unmeasured square blocks has trace norm at most $`E/(K+1)`$ by positivity. Normalizing each entire matrix costs at most $`E/(D+1)`$ in trace norm. Together these discrepancies are $`o(\epsilon)`$. The triangle inequality proves the desired error for sufficiently small $`\epsilon`$.

## Why the disk suffices

For each entry the Plancherel formula uses the kernel $`\overline{\langle k|D(z)|j\rangle}`$ against $`\chi_\rho`$. Factor the displacement into normally ordered exponentials. With $`t=|z|^2`$, the term removing all $`j`$ and creating all $`k`$ has modulus $`e^{-t/2}t^{(j+k)/2}/\sqrt{j!k!}`$. The ratio of the term with $`l`$ photons left in place to this one in modulus is

```math
\frac{j!k!}{(j-l)!(k-l)!\,l!\,t^l}
\le\frac{(jk/t)^l}{l!}.
```

Sum absolute values. For $`t\ge R^2`$, replace the exponential of $`jk/t`$ by $`e^K`$. Since $`t^j/j!`$ increases up to the cutoff in this range, an envelope is

```math
H(t)=e^{K-t/2}\frac{t^{(D+K)/2}}{\sqrt{D!K!}}.
```

Put $`\lambda=(1+c)^2`$. Stirling's bound gives

```math
\ln H(\lambda D)
\le -D(\lambda-1-\ln\lambda)/2+o(D)
```

because $`K\ln D=o(D)`$. The logarithmic derivative is $`-1/2+(D+K)/(2t)`$, uniformly bounded above by a strictly negative constant throughout the tail for small error. The input characteristic has modulus at most one. The radial integration measure is exactly $`dt`$ after angular averaging. Thus the neglected integral is exponentially small in $`D`$, uniformly even for inputs with rare enormous photon counts.

## Reuse every observation

Sample $`z`$ uniformly in the disk on each trial, obtain the [unit score](README.md#what-the-detector-sees) $`Y`$, and for every selected entry average

```math
R^2\,Y\,e^{a|z|^2/2}
\overline{\langle k|D(z)|j\rangle}.
```

Its mean is the disk integral and its modulus is bounded by $`R^2e^{aR^2/2}`$ by unitarity. Apply Hoeffding to real and imaginary parts at tolerance $`\delta/4`$ and take a union bound over at most $`(D+1)^2`$ entries. For example $`32 R^4 e^{aR^2}\delta^{-2}\ln(12(D+1)^2)`$ trials rounded up suffice once the tail is below half the tolerance. Hence

```math
\ln N\le a(1+c)^2 D+O(\ln(1/\epsilon)).
```

Send the error to zero, then $`c`$ to zero. Separate homodyne is an allowed joint strategy. [The reverse inequality](converse.md) must therefore control even the best entangled measurement across outputs.
