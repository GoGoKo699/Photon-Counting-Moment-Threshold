# Increasing the brightness with a collective fourth moment

[Overview](../README.md) · [Starting result](result.md) · [Finite check](../verification/check_walsh_contrast.py)

Keep n = 2^m ≥ 32, uniform positive transmission and the [factorial convention](result.md). Allow arbitrary mean μ per mode and set b = (1+μ)/(nμ). Restrict the shifts t of the centered pair correlations Fₜ to nonzero strings with last bit zero. Write M = n/2 and index the unnormalized Walsh matrix H of size M by the remaining bits. Choose a real unit vector a satisfying

    Ha = −√M a,      a₀ = 0.

Such a vector exists. H² = M I and trace H = 0, so the negative eigenspace has dimension M/2 before imposing one linear equation. The zeroth row then gives sum aₜ = 0. One can project two coordinate vectors onto the negative eigenspace and combine them to cancel the zeroth entry. Trying every coordinate if needed spans the eigenspace.

## Exact brightness window for these contrasts

For G = sum aₜ Fₜ the factorial evaluation of G² is

    (2+8b)/n − 2b² √M.

It is negative exactly when n b² √M > 1+4b. For μ = c n^(−1/4) with fixed 0 < c < 2^(−1/4) this holds for large n, since n b² √M tends to 1/(√2 c²). Meanwhile b < 1/4 eventually. The [same explicit classical mixture](result.md) matches every moment through degree three, and the degree-four contrast rules out every classical intensity law. No smaller degree suffices. At this brightness the earlier two-shift square becomes positive.

To verify the formula, apply the centered Wick expansion to every pair t,s. The unwanted all-anomalous cross terms vanish since t+s cannot be the all-ones string. The remaining all-anomalous terms give b²(3+2Hₜₛ). Two normal contractions give 4b/n off diagonal and 12b/n on diagonal. Four give 2/n on diagonal and zero otherwise. Terms constant in t,s vanish on every zero-sum contrast. The remaining quadratic form is the identity times (2+8b)/n plus 2b² H. Its minimum on allowed unit contrasts is the displayed value by the spectrum and the feasible vector above. This also rules out an improvement by a different zero-sum combination restricted to these shifts. Other quartics need not obey this limit.

For each shot expand the whole square in formal monomials before substituting factorials. Squaring the observed scalar G would produce a nonnegative number. The gain is in the range of input brightness for population moments. It does not give a uniform finite-sample bound with unknown tails or at vanishing transmission.
