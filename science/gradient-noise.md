# When adjacent noise cancels

Use the [fixed aperture](calibration.md) with $`x_j=j/(N-1)`$, j from 0 to N−1. Each site has one binary occupation and one exposure. Occupation one accumulates

```math
\beta x_j^d+\sum_{a\lt d}\alpha_a x_j^a
 + \zeta_j-\zeta_{j-1}+\sigma\xi_j.
```

Here all ζ and ξ are independent standard real Gaussians, including the boundary variable at index −1. The receiver knows $`0\le\sigma\le1`$ but sees no noise record. Fix integer degree $`d\ge1`$, arbitrary lower coefficients and a known bounded nondegenerate closed interval I for β. Allow k-producible preparation, including mixtures, and arbitrary joint readout.

**One-exposure theorem.** For sufficiently large N and uniformly over $`1\le k\le N`$ and the stated noise strengths, minimax mean squared error averaged over noise and outcomes is

```math
R^*_{N,k}(\sigma)=\Theta_{d,I}\left(\frac1{Nk}+\frac{\sigma^2}N\right).
```

Each marginal phase error has variance at least two. Nevertheless, for $`\sigma^2=O(1/k)`$ the full depth-dependent precision order survives. Larger independent noise caps the useful group size at order $`1/\sigma^2`$. At fixed positive independent variance the scaling is the same as for product input, allowing for constant factors.

## Two obstructions

At zero noise the generator of the β shift is the sum of occupied-site weights $`x_j^d`$. On product blocks of size at most k the sum of squared generator diameters is at most $`k\sum_j x_j^{2d}\le Nk`$. Variances add and each is at most a quarter of the squared diameter. A shift of $`c/\sqrt{Nk}`$ therefore gives trace distance at most c/2 by integrating pure-state speed, then using convexity for mixtures. Averaging independent-of-β rotations cannot increase this bound.

For positive σ give the receiver the real values $`\beta x_j^d+\sigma\xi_j`$, fixing the lower coefficients to zero. These values can simulate the quantum output by separately sampling ζ and applying the phases. Two coefficients separated by $`c\sigma/\sqrt N`$ have Gaussian relative entropy at most $`c^2/2`$, hence total variation at most c/2. In either test choose interior points and small fixed c. Assigning an estimate to the nearer point costs an error only if its deviation reaches half the separation. Constant binary testing error thus forces the square of each separation in worst-case risk. The maximum controls their sum within two.

## A coherent difference with bounded variance

Take $`D=2^d`$ and $`T=\lfloor\rho N\rfloor`$ with fixed positive ρ so small that DT fits and hI has length below π/2, where

```math
h=d!\,2^{d(d-1)/2}\left(\frac{T}{N-1}\right)^d.
```

For each offset s use the D sites $`s+tT`$ for t from 0 to D−1. Their signs $`w_t=(-1)^{d-\mathrm{popcount}(t)}`$ implement the product of forward differences at steps $`T,2T,\ldots,2^{d-1}T`$. The signed signal sum is exactly $`h\beta`$, since each difference lowers degree by one and multiplies the leading coefficient by the previous degree and the step in physical coordinates. In particular h stays bounded away from zero.

Use b consecutive offsets starting at s. The two words occupy respectively all positive and all negative sites of these b stencils. Prepare their equal superposition on bD sites. The signed gradient noise is exactly

```math
\sum_{t=0}^{D-1} w_t
(\zeta_{s+b-1+tT}-\zeta_{s-1+tT}).
```

Use offsets 0 through T−2 only, and skip one offset between groups. Within each column the endpoints are then distinct, and the unused final offset also guards the boundary between columns. All groups have disjoint noise variables even before telescoping. The relative angle is normal with mean $`bh\beta`$ and variance $`2D+bD\sigma^2`$. Measuring the two logical quadratures on separate groups gives signs with means

```math
v_b\cos(bh\beta),\qquad v_b\sin(bh\beta),\qquad
v_b=\exp[-D-bD\sigma^2/2].
```

Choose the logical Y orientation for the displayed sign. For $`b\sigma^2\le1`$ visibility is bounded below by $`e^{-3D/2}`$. The constant may be small. All groups are exposed simultaneously.

## Unwrapping a whole interval

First suppose $`k\ge D`$. Work with $`\theta=h(\beta-\mathrm{mid}(I))`$, subtracting the known phase in each measurement. Let B be the largest power of two at most

```math
\min\{\lfloor k/D\rfloor,\,\sigma^{-2},\,\delta T\}
```

with infinite second entry at zero and a sufficiently small fixed δ chosen below. For each power of two b from one through B use m groups for each quadrature. The argument of the two sample means estimates $`b\theta`$ modulo a turn. Use any fixed convention at zero. For circular error η in radians,

```math
\Pr(|\eta|\gt\pi/8)\le 4 e^{-c_d m},
\qquad \mathbb E \eta^2\le C_d/m.
```

Indeed divide by the known visibility and project to the nearest unit vector. The chord error is at most twice the raw vector error, angular error at most π/2 times chord error. Apply bounded-sign Hoeffding and the variance bound to the two coordinates.

For every b below B choose $`m_b=\lceil A\log(eT/b)\rceil`$ for large fixed A so failure is at most $`4(b/T)^3`$. The guarded offset cost is at most

```math
2\sum_{b\lt B}(b+1)m_b\le C_A B[1+\log(T/B)].
```

Sum the geometric scales backwards from B. Choose δ so this costs at most T/3. At B allocate $`m_B=\lfloor T/(8(B+1))\rfloor`$ per quadrature, costing at most T/4, with $`m_B=\Theta(T/B)`$. This fits the stated offset range even with guards.

Start with estimate zero. At each b choose the lift of the measured angle divided by b closest to the previous estimate. With no failures through b, absolute θ error is at most $`\pi/(8b)`$. At one this follows from the initial arc, and afterwards the correct lift lies within $`3\pi/(8b)`$ of the preceding estimate. Even on failure an update moves by at most $`\pi/b`$. A first failure at b thus leaves final error at most a constant divided by b, summing the remaining dyadic movements. This also holds for failure at the first scale.

The total contribution to squared error from first failures below B is bounded by a constant times

```math
\sum_{b\lt B} b^{-2}(b/T)^3=O(B/T^3)=O(1/(TB)).
```

On success through the coarse scales, the good final lift contributes at most $`C_d/(m_B B^2)`$ by the circular second moment. The bad final lift has the same order by its failure probability and movement bound. Divide by h, undo the centering and clip to I. Since $`B=\Theta_{d,I}(\min\{k,\sigma^{-2}\})`$, this attains the claim.

If $`k\lt D`$ use only single stencils with the same guards, starting in product plus states. Project after exposure onto the span of the two words. The probability $`2^{1-D}`$ is constant independently of all phases and success yields the required logical state. Record zero on failure. This multiplies visibility by a fixed factor, so order N separate stencils at scale one give order 1/N risk, including every failure.

## Relation to correlated sensing

[Jeske, Cole and Huelga](https://arxiv.org/abs/1307.6301) established that spatial correlations can preserve Heisenberg scaling. Here a particular nearest-neighbor covariance gives an explicit threshold in independent noise for one exposure, finite preparation depth and a global nuisance-resistant estimate. The [deterministic calibration law](calibration.md) instead treats worst-case bounded site shifts. It cannot use Gaussian cancellation or average over error draws.
