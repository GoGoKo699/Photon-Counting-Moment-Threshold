# How many photon-count moments reveal nonclassical light?

Mean counts, pair coincidences and every third-order count moment can all agree with classical light. **A fourth-order test separates the same source from every mixture of coherent states.**

The source uses n identical squeezed vacua, with n a power of two at least 32 and a total mean of √n photons. A passive interferometer imprints Walsh signs on the pair correlations. Those signs first survive averaging in the fourth-order test.

| Information available | Conclusion |
| --- | --- |
| Every count moment through degree three | One explicit coherent-state mixture matches them all. |
| A fourth-order factorial count statistic | Its normalized expectation is −4/n + 8/n². Every classical mixture gives a nonnegative value. |
| Additional access to the total count in each shot | A bounded test gives a finite-sample guarantee against arbitrarily bright classical outliers. |

The separation holds after any **positive uniform transmission** with ideal photon-number resolution. The number of shots needed can increase with loss. The result addresses optical nonclassicality, and gives no computational hardness guarantee.


## Further reading and checks

Read the [proof and references](science/result.md) or follow the [30 learning milestones](learning/README.md). The [verification script](verification/check.py) runs with `python3 verification/check.py`.

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Increasing the brightness with a collective fourth moment

Combining many pair correlations in one Walsh eigenvector extends the fourth-moment separation from total mean √n to order n^(3/4), while every moment through degree three still has a classical realization.

[Proof and scope](science/walsh-contrast.md) · [Reproduce the calculation](verification/README.md#walsh-contrast)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
