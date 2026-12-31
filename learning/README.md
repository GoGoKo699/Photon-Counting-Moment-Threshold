# Which moments survive thinning?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with C. C. Gerry and P. L. Knight, [*Introductory Quantum Optics*](https://www.cambridge.org/highereducation/books/introductory-quantum-optics/FE693BC6459D0E6B48EFC5307665D054/coherent-states/7C98D94E12F4E447A6DF73EC91326572), chapter 3, Coherent States.

A coherent output gives Poisson counts conditional on its intensities. Falling factorials convert these counts to powers of intensities. Any classical mixture must therefore assign nonnegative expectation to every square of an intensity polynomial.

The first 9 steps establish the objects needed to ask **which moments survive thinning?** The remaining 21 develop the argument for **at what degree does a classical model fail?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Label ports by binary vectors and work out their dot products.

**M02** · Verify orthogonality of the normalized Walsh matrix.

**M03** · Construct the passive square root using the two eigenspaces.

**M04** · Check why applying the real Walsh matrix alone would fail.

**M05** · Compute a squeezed mode’s two second moments.

**M06** · Propagate normal and anomalous moments through mixing.

**M07** · Include uniform attenuation by vacuum ports.

**M08** · Distinguish a coherent-state mixture from a classical simulation algorithm.

**M09** · Derive conditional Poisson falling-factorial moments.

## At what degree does a classical model fail?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M10** · Express a repeated-index count moment in normal order.

**M11** · Evaluate second moments with the Gaussian pairing rule.

**M12** · Enumerate the three multiplicity types at degree three.

**M13** · Check that the proposed conditional variance is strictly positive.

**M14** · Find a two-point law from variance and third central moment.

**M15** · Verify positivity of both conditional intensities.

**M16** · Average over the common sign and match every third-order pattern.

**M17** · Derive the translation cancellation in the difference of two pair sums.

**M18** · Write its factorial count statistic including repeated port labels.

**M19** · Remove internal normal contractions by centering.

**M20** · Evaluate the three anomalous matching signs.

**M21** · Use binary characters to average the interference terms.

**M22** · Count the two-normal contractions at coincident pairs.

**M23** · Count the four-normal contractions and obtain the final sign.

**M24** · Substitute the square-root total brightness.

**M25** · Check when changing the input brightness reverses the sign.

**M26** · Prove positivity of the tilted statistic under classical mixing.

**M27** · Derive the change in transmission and squeezing under count weighting.

**M28** · Use the total count to bound the tilted statistic.

**M29** · Infer a conservative finite-shot threshold using independent repetitions.

**M30** · Reproduce the full Wick enumeration and distinguish the two witness guarantees.

[Return to the result](../README.md)

## Increasing the brightness with a collective fourth moment

Project two coordinate vectors into the negative Walsh eigenspace. How can you cancel their constant coordinate while retaining the negative eigenvalue?

[Starting result](../science/result.md) · [Solution](../science/walsh-contrast.md) · [Finite example](../verification/check_walsh_contrast.py)
