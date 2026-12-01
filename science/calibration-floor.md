# Sharp calibration floor for passive field sensing

[Science map](README.md) · [Calibrated receiver](calibration.md) · [Finite checks](../verification/README.md)

A systematic phase shift can imitate a change in the leading field coefficient. The largest change it can conceal is fixed by a Chebyshev polynomial. A passive array attains that limit by realizing the associated interpolation weights with distinct binary sensors.

## Model and result

Use the [fixed-aperture model](calibration.md#model-and-precision-law). Each site $`x_j=j/(N-1)`$ experiences one phase $`\beta x_j^d+\sum_{a=0}^{d-1}\alpha_a x_j^a+e_j`$, where $`|e_j|\le\epsilon`$. The degree $`d\ge1`$ and nondegenerate closed interval $`I`$ for $`\beta`$ are fixed. The lower coefficients and deterministic site errors are unknown. Preparation has entanglement depth at most $`k`$, and joint readout is allowed.

For every sequence with $`1\le k\le N`$, $`\epsilon\to0`$ and $`A=\epsilon\sqrt{Nk}\to\infty`$, the optimal worst-case mean-square error satisfies

```math
\lim\frac{R^*_{N,k}(\epsilon)}{\epsilon^2}=2^{4d-2}.
```

The leading coefficient is 4 for a gradient, 64 for curvature, and 1024 for a cubic field term. The limit includes separable preparation when the calibration dominates its statistical error. The degree and aperture are fixed throughout.

## Two fields with the same exposure

Let $`T_d`$ denote the Chebyshev polynomial of the first kind. The monic polynomial $`p_d(x)=2^{1-2d}T_d(2x-1)`$ has uniform norm $`2^{1-2d}`$ on the aperture. Choose a base field with leading coefficient $`\beta_0`$ in the interior of $`I`$. Add and subtract $`2^{2d-1}\epsilon p_d(x)`$ to obtain two allowed fields for small $`\epsilon`$. Give each field site shifts equal to the negative of its added term. The shifts obey the budget and the channels coincide at every site.

On the common outcome distribution, the average squared loss at the two leading coefficients is the squared loss at $`\beta_0`$ plus $`2^{4d-2}\epsilon^2`$. This lower bound holds for every probe and readout.

## Interpolation with binary occupations

Consider $`d+1`$ distinct nodes $`z_0,\ldots,z_d`$ in increasing order. The leading coefficients of their Lagrange interpolation polynomials are

```math
v_i=\prod_{j\ne i}(z_i-z_j)^{-1}.
```

Applying the interpolation identity to monomials gives $`\sum_i v_i z_i^a=0`$ for $`a\lt d`$ and $`\sum_i v_i z_i^d=1`$. At the extrema $`z_i=(1-\cos(i\pi/d))/2`$, the signs of $`v_i`$ agree with the signs of $`T_d(2z_i-1)`$. Taking the leading coefficient of that polynomial gives $`\sum_i |v_i|=2^{2d-1}`$ at these nodes.

Choose distinct rational nodes $`z_i=q_i/D`$ near the extrema, with $`0\le q_0\lt\cdots\lt q_d\le D`$, and fix them while taking the statistical limit. Multiplying the weights by a common positive rational $`C`$ gives signed integers $`a_i=Cv_i`$. Each physical site can contribute only one signed occupation difference. The following construction converts the multiplicities into distinct sites while preserving the exact lower-moment constraints.

Set $`p=\max(2,\max_i|a_i|)`$. Partition the integers $`0,\ldots,p^{d+1}-1`$ by the sum of their base-$`p`$ digits modulo $`p`$. The [Prouhet classes](../references/RELATED_WORK.md) have equal power sums through degree $`d`$. In the digit expansion of the $`\ell`$th power with $`0\le\ell\le d`$, each monomial omits at least one of the $`d+1`$ digits. For each choice of the other digits, exactly one omitted digit gives any prescribed residue, so the monomial sums agree among classes. Each class contains $`p^d`$ integers.

Put $`T=\lfloor N/A^{1/4}\rfloor`$ and $`L=\lfloor(N-Tp^{d+1})/D\rfloor`$. At node $`i`$, select any $`|a_i|`$ distinct digit classes. For each translation $`0\le s\lt T`$, take the sites

```math
q_i L+T r+s,\qquad r\text{ in the selected classes at node }i.
```

Assign them sign $`\operatorname{sgn}(a_i)`$. The two stencil words occupy respectively the negative and positive sites. Within each cluster the index determines both $`r`$ and $`s`$. The clusters occupy $`o(N)`$ consecutive index positions per node and lie a distance of order $`N`$ apart for sufficiently large $`N`$. Consequently all $`T`$ stencils are disjoint. Their indices lie in the array because $`D L+Tp^{d+1}-1\le N-1`$.

To evaluate the signed moment of order $`\ell\le d`$, expand $`(q_i L+T r+s)^\ell`$ in powers of $`q_i L`$. The equal power sums make the factor from $`T r+s`$ common to all the residue classes. After summing nodes, terms with a power of $`q_i`$ below $`d`$ vanish by the interpolation identities. This leaves zero for every normalized lower moment and the same positive order-$`d`$ charge for each translation,

```math
h=Cp^d\left(\frac{D L}{N-1}\right)^d.
```

Each stencil uses $`S=p^d\sum_i|a_i|`$ sites. Its relative exposure phase is $`h\beta+\xi_s`$ with $`|\xi_s|\le S\epsilon`$. Since $`D L/(N-1)\to 1`$, the ratio $`S/h`$ approaches $`\sum_i|v_i|`$.

## Receiver and global error bound

For $`k\ge S`$ form $`m=\lfloor T/b\rfloor`$ disjoint groups of $`b=\min\{\lfloor k/S\rfloor,\lfloor T/A^{1/4}\rfloor\}`$ stencils. Use the [sine-amplitude Fourier receiver](calibration.md#equal-gap-stencils-and-a-finite-receiver) on each group. Prepare its $`q`$th word in the positive configuration on the first $`q`$ stencils and in the negative configuration on the rest. Each group has at most $`k`$ sensors and all its words have identical lower moments. Score its Fourier outcome $`\alpha`$ by $`e^{i\alpha}/\cos[\pi/(b+2)]`$.

The average score $`W`$ has expectation $`e^{ih\beta}`$ times a convex average of $`e^{i\xi_s}`$. For sufficiently small calibration errors, its expected phasor has angular shift bounded by $`S\epsilon`$ and modulus at least $`\cos(S\epsilon)`$. Independence holds for fixed field and error vector. The variance of the average about its expectation is $`O(1/(mb^2)+\epsilon^2/m)`$, by the normalized Fourier score's squared modulus and the lower bound on its mean modulus. In the stated limit $`m\to\infty`$ and

```math
\epsilon^2mb^2\;\ge\;c\min\{A^{7/4},A^{5/4}\}\;\longrightarrow\;\infty.
```

Indeed, $`T\asymp N A^{-1/4}`$, $`b\gtrsim\min(k,N A^{-1/2})`$, and $`mb^2\ge Tb/2`$. For the two terms in the minimum use $`\epsilon^2 Nk=A^2`$ and $`N\ge k`$. All constants here may depend on the fixed rational design.

When $`k\lt S`$, prepare a product of $`|+\rangle`$ states on each stencil and use the [two-word projection](calibration.md#equal-gap-stencils-and-a-finite-receiver) after exposure. Its success probability is $`2^{1-S}`$ for every field and error vector. Give failures score zero and normalize the successful score by the success probability. The mean is the same phasor average with one stencil per group. The variance is $`O(1/T)`$, and $`\epsilon^2 T\asymp A^{7/4}/k\to\infty`$ because $`k`$ is bounded in this case. All exposures count, including failed projections. Both cases give $`\mathbb E|W-\mathbb E W|^2=o(\epsilon^2)`$ uniformly in the admissible fields and errors.

To resolve the phase branch, place three independent coarse receivers on disjoint subarrays of length proportional to $`N`$ in the gaps outside the clusters. Even a single gap between two consecutive nodes can accommodate all three. Rescaling each subarray to unit aperture rescales its leading coefficient by its aperture width to power $`d`$, bounded away from zero. The [bounded-interval guarantee](calibration.md#model-and-precision-law) gives MSE $`O(\epsilon^2)`$ on each. The median misses any fixed positive tolerance with probability $`O(\epsilon^4)`$.

Select the lift of the fine phase divided by $`h`$ nearest to the median and clip it to $`I`$. If the fine score vanishes, use the clipped median. When the median is sufficiently close to $`\beta`$ and the observed phasor sufficiently close to its expectation, the phase branch is unique and correct. The tolerances can be fixed along the sequence because $`h`$ has a finite positive limit, the bias tends to zero, and the expected modulus tends to one. The phase map near the expected phasor is uniformly Lipschitz on that event. Thus the fine sampling error is $`o(\epsilon)`$ in root mean square there. By the variance and median bounds, the exceptional event has probability $`o(\epsilon^2)`$ and clipping bounds its contribution to squared error. This yields

```math
\limsup\frac{R^*_{N,k}(\epsilon)}{\epsilon^2}
\le \left(\sum_i |v_i|\right)^2.
```

Continuity at the Chebyshev nodes allows the right side to approach $`2^{4d-2}`$ for designs fixed before taking the limit. This matches the two-field bound. The proof does not bound array size uniformly as the degree or rational-design accuracy grows.

## A six-site cubic stencil

For a smaller construction at $`d=3`$, take positive integers $`a=b+c`$ with $`b\lt c`$. For each translation $`s`$, use the following indices and occupation differences.

| Site index | Difference |
| --- | ---: |
| $`s`$ | −1 |
| $`s+a-c`$ | +1 |
| $`s+a-b`$ | +1 |
| $`s+a+b`$ | −1 |
| $`s+a+c`$ | −1 |
| $`s+2a`$ | +1 |

About the center $`s+a`$, the even moments cancel by antisymmetry and the first moment is $`2(a-b-c)=0`$. The cubic moment numerator is $`2(a^3-b^3-c^3)=6abc`$. For $`0\le s\lt T`$, choose $`a=\lfloor(N-T)/2\rfloor`$, $`b=\lfloor(a-T)/2\rfloor`$, and $`c=a-b`$. The separation $`c-b\ge T`$ and the macroscopic remaining gaps make the translated stencils disjoint for large $`N`$. Then $`6abc/(N-1)^3\to3/16`$. The same receiver attains the cubic bias factor $`6/(3/16)=32`$ and the squared-error coefficient 1024.
