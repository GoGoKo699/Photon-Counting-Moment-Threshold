# The first counting moment that certifies nonclassical light

For a particular family of Gaussian optical networks, knowing every one-, two- and three-point photon-count moment, including repeated ports, is consistent with classical light. One fourth-order statistic reverses that conclusion. The distinction concerns mixtures of coherent states. A classical computer simulating the experiment is not restricted to such light.

## Source, optics and measurement

Use $`n=2^m\ge32`$ modes, labeled by binary vectors of length $`m`$. Write $`+`$ for bitwise addition and $`i\cdot j`$ for the binary inner product. Define

```math
H_{ij}=(-1)^{i\cdot j},\qquad W=H/\sqrt n,\qquad
P_\pm=(I\pm W)/2,\qquad U=P_++iP_-.
```

Character orthogonality gives $`W^2=I`$. Thus $`U`$ is passive and unitary with $`UU^{\mathsf T}=W`$. It is the **pairing** that has Walsh signs. A bare real Walsh transformation of identical aligned squeezers would give $`UU^{\mathsf T}=I`$ and would fail here. The unitary follows by orthogonally diagonalizing $`W`$, applying phase $`i`$ on its negative eigenspace and reversing the diagonalizer.

Feed the modes with identical pure, aligned squeezed vacua, each of mean $`\mu=1/\sqrt n`$ photons. Choose their common phase to give positive anomalous covariance before mixing. The total mean is $`\sqrt n`$. Apply uniform vacuum loss of transmissivity $`0\lt\eta\le1`$, then resolve all photon numbers $`N_i`$. The output annihilation operators have moments

```math
\langle a_i^\dagger a_j\rangle=\eta\mu\,\delta_{ij},\qquad
\langle a_i a_j\rangle=\eta\sqrt{\mu(1+\mu)}\,W_{ij}.
```

Indeed each input is obtained by a single-mode Bogoliubov transformation with coefficients $`\sqrt{1+\mu}`$ and $`\sqrt\mu`$. Passive mixing acts by $`U`$ and independent vacuum ports scale both normally ordered second moments by $`\eta`$. The centered Gaussian state obeys Wick's rule. The formulas below also work at other positive brightnesses when stated explicitly.

Call the light classical if the detected state is a genuine probability mixture of multimode coherent states. Conditional on their amplitudes, counts are independent Poisson variables with nonnegative intensities. Unlimited classical dependence among intensities is allowed. Results concern the given counting basis.

## Polynomial convention and theorem

Set $`\lambda=\eta\mu`$ and $`b=(1+\mu)/(n\mu)`$. For a polynomial in formal variables $`X_i`$, define $`\mathcal M`$ as its mean after replacing **each entire monomial** by the corresponding factorial count statistic,

```math
\prod_i X_i^{k_i}\ \longmapsto\
\prod_i\frac{(N_i)_{k_i}}{\lambda^{k_i}},\qquad
(N)_k=N(N-1)\cdots(N-k+1),\quad (N)_0=1 .
```

This is linear and is generally not multiplicative. For classical light, $`\mathcal M`$ is expectation over intensities divided by $`\lambda`$. In particular every real polynomial square has nonnegative value if its moments exist. Conversely any joint law of nonnegative normalized intensities can be realized by coherent states of amplitudes equal to the square roots of the corresponding physical intensities. Falling factorials and ordinary powers span the same polynomial spaces at each total degree.

For the stated source **every** count moment of degree at most three is reproduced by a single classical mixture. Let $`u,v`$ be the first two distinct coordinate vectors of the binary label space. For

```math
F_t=\frac1n\sum_i (X_i-1)(X_{i+t}-1)
```

the fourth-order witness is

```math
\boxed{\mathcal M[(F_u-F_v)^2]=-\frac4n+\frac8{n^2}\lt0.}
```

Thus degree four is the minimum degree of joint count moments needed to exclude the entire classical class, at every positive uniform transmission. This statement is about population moments, with no claim that they are estimated precisely from a constant number of shots.

## A single classical mixture through degree three

For distinct labels $`i,j,k`$, the complete list up to permutations is

| Monomial | Normalized factorial moment |
| --- | ---: |
| $`X_i`$ | 1 |
| $`X_i^2`$ | $`2+b`$ |
| $`X_i X_j`$ | $`1+b`$ |
| $`X_i^3`$ | $`6+9b`$ |
| $`X_i^2X_j`$ | $`2+5b`$ |
| $`X_i X_j X_k`$ | $`1+3b`$ |

To check this table, write all creators first, then the annihilators. Pair one creator with one annihilator only at equal labels, with normalized weight one. Two creators or two annihilators give weight $`\sqrt b\,H_{ij}`$. At degree three, the all-normal terms are the permutations of identical indices. The other terms contain one normal contraction, with respectively 9, 5 or 3 possible choices for the three multiplicity patterns. The remaining two anomalous contractions multiply to $`b`$. Degree two follows by the same rule.

Draw a common fair sign $`s`$. Conditional on it, use independent normalized intensities of mean $`R=1+s\sqrt b`$, variance $`w=1+2s\sqrt b`$ and third central moment 2. These numbers are feasible because $`0\lt b\lt1/4`$ for the chosen sizes, so $`0\lt w=R^2-b\lt R^2`$. Choose distances $`x,y\gt0`$ with

```math
xy=w,\qquad y-x=2/w .
```

Take values $`R-x,R+y`$ with probabilities $`y/(x+y),x/(x+y)`$. Since $`x\lt\sqrt w\lt R`$ both intensities are positive. The central moments are $`xy`$ and $`xy(y-x)`$ as required.

Averaging over the sign gives $`\mathbb E R^2=1+b`$, $`\mathbb E R^3=1+3b`$, $`\mathbb E w=1`$ and $`\mathbb E Rw=1+2b`$. At degree three the required expectations are those of $`R^3+3Rw+2`$, $`R^3+Rw`$ and $`R^3`$. They match the table. Multiplying the sampled intensities by $`\lambda`$ gives the coherent-state construction. It works before loss by using $`\mu`$ in place of $`\lambda`$ and applying the same loss physically.

## Counting the fourth-order interference terms

In $`\mathcal M(F_tF_s)`$ the four positions have labels $`i,i+t,j,j+s`$. Centering by one removes all normal contractions internal to a position by inclusion-exclusion. Identical labels on distinct positions can still pair. Average over all $`n^2`$ ordered choices of $`i,j`$. There can be zero, two or four normal contractions because the remaining creators and annihilators must pair among themselves.

**Zero normal contractions.** Each side has three perfect matchings, with signs

```math
A=H_{i,i+t}H_{j,j+s},\qquad
B=H_{i,j}H_{i+t,j+s},\qquad
C=H_{i,j+s}H_{i+t,j}.
```

The contribution is $`b^2(A+B+C)^2`$. Here $`BC=(-1)^{t\cdot s}`$. In $`AB`$ and $`AC`$ the coefficients of both free labels in the character exponent are $`{\bf 1}+t+s`$, where $`{\bf 1}`$ is the all-ones binary vector. This vector is nonzero for our choices $`t,s\in\{u,v\}`$. Both averages vanish. We obtain $`b^2(3+2(-1)^{t\cdot s})`$. The two diagonal terms minus twice the cross term give $`-8b^2`$.

**Two normal contractions.** If $`t=s`$ there are $`2n`$ ordered pairs of starting labels giving the same unordered pair of ports. Every other choice has no overlaps. With two repeated labels there are four directed contractions between different positions with equal labels. Any two of these four can be used, giving six choices. The remaining anomalous factors multiply to $`b`$ since the remaining label multisets coincide. If $`t\ne s`$, the two pairs can share at most one label. There are $`4n`$ ordered starts sharing one, and only its reciprocal pair of normal contractions is available. Thus the diagonal average is $`12b/n`$ and the cross average is $`4b/n`$, contributing $`16b/n`$ to the square.

**Four normal contractions.** Only equal pairs can be fully contracted, in exactly one way after centering. The two diagonal terms contribute $`4/n`$.

Together, at arbitrary positive input brightness,

```math
\mathcal M[(F_u-F_v)^2]
=-8b^2+\frac{16b+4}{n}
=-\frac8{n^2\mu^2}+\frac4n+\frac8{n^2}.
```

Substituting $`\mu=n^{-1/2}`$ proves the theorem. The measured polynomial is a normally ordered square. Squaring two measured pair-count sums directly leaves positive shot noise in the result and can never give a negative observation.

## A bounded test when bright classical outliers are possible

The fourth-order statistic is unbounded. A separate test gives finite-shot confidence even against classical alternatives with unrestricted intensity tails, at the price of using the complete total count as well. Assume independent identical repetitions and known transmission.

Write $`Y`$ for the per-shot factorial statistic above, $`N=\sum_iN_i`$, and set

```math
q=1-\frac1{4(1+\eta\sqrt n)},\qquad Y_q=q^N Y .
```

This is no longer a degree-four polynomial. For independent Poisson counts of means $`L_i`$, multiplying probabilities by $`q^N`$ gives the law with means $`qL_i`$ times the positive factor $`e^{-(1-q)\sum_iL_i}`$. Thus every classical mixture has nonnegative expectation of $`Y_q`$.

For the squeezed source put $`q'=1-\eta+\eta q`$. Given pre-loss counts, each photon contributes tilt weight $`q`$ if detected and 1 if lost. The tilt contributes $`q'`$ per incident photon and changes the effective detection probability to $`\eta'=\eta q/q'`$. Normalizing the tilted pre-loss law corresponds to applying the amplitude filter $`(q')^{\hat N/2}`$, where $`\hat N`$ is total photon number. This commutes with passive mixing. In each squeezed input the coefficient of $`|2l\rangle`$ is proportional to $`\sqrt{(2l)!}\,(\mu/(1+\mu))^{l/2}/(2^l l!)`$ up to its common squeezing phase, as follows by expanding the exponential of pair creation. The filter multiplies this by $`(q')^l`$, so the effective brightness is

```math
\mu'=\frac{(q')^2\mu}{1+(1-(q')^2)\mu}.
```

The linear and constant terms in $`F_u-F_v`$ cancel by translation. Its square is homogeneous of degree four, so the normalization fixed for the original apparatus gives

```math
\mathbb E Y_q=Z\left(\frac{\eta'\mu'}{\eta\mu}\right)^4
\left(-\frac8{n^2(\mu')^2}+\frac4n+\frac8{n^2}\right),
\qquad Z=\mathbb E q^N.
```

Since $`Z\ge1-(1-q)\mathbb E N\ge3/4`$, $`\eta'/\eta\ge3/4`$ and $`9/32\le\mu'/\mu\le1`$, this is at most $`-1/(1000n)`$ for the chosen family.

A crude range bound is $`|Y_q|\le4 q^N N^4/\eta^4`$. Each of the four sums after expansion counts a subset of ordered distinct-photon quadruples, and $`n^2\lambda^4=\eta^4`$. Using $`q^N\le e^{-(1-q)N}`$ gives a deterministic upper bound on absolute value

```math
L=\frac4{\eta^4}\left(\frac4{e(1-q)}\right)^4 .
```

By Hoeffding's inequality, thresholding the empirical mean at $`-1/(2000n)`$ makes each error at most $`\alpha`$ with $`\lceil2L^2(2000n)^2\ln(1/\alpha)\rceil`$ repetitions. The constants are deliberately loose. No optimality or practical shot budget follows. The original minimal-degree result uses the untilted moments only.

## Prior work and checks

[Cardin and Quesada](https://arxiv.org/abs/2212.06067) give Gaussian photon-number moment and cumulant formulas. [Phillips et al.](https://arxiv.org/abs/1807.11294) analyze two-point validation of Gaussian boson sampling. [Dellios, Reid and Drummond](https://arxiv.org/abs/2411.11228) discuss photon-number-resolving validation tests. A positive-P simulation on doubled phase space need not represent physical coherent-state mixtures. [Kovtoniuk et al.](https://arxiv.org/abs/2310.14263) and [Krishnaswamy et al.](https://arxiv.org/abs/2603.06237) develop general nonclassicality criteria. The matched classical construction and explicit negative moment here identify the minimum degree for a specific multimode family.

The network parameters differ from the [large-scale sampling experiment](https://arxiv.org/abs/2508.09092). This analysis makes no inference about a particular apparatus. Nor does it imply that the state is hard to simulate using methods such as [classical loop sampling](https://github.com/GoGoKo699/Gaussian-Loop-Sampling).

The [standard-library check](../verification/check.py) enumerates all Gaussian pairings with their label multiplicities, compares them with the explicit intensity law and evaluates the fourth-order observable. The derivation assumes ideal number resolution, uniform vacuum loss and no dark counts.

## Increasing the brightness with a collective fourth moment

Combining many pair correlations in one Walsh eigenvector extends the fourth-moment separation from total mean √n to order n^(3/4), while every moment through degree three still has a classical realization. See the [derivation and assumptions](walsh-contrast.md).
