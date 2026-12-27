# The exceptional frequency for the winding of a stationary Gaussian process

Zhouding Liu · 27 December 2026 · AI-assisted preprint without independent peer review.

[Manuscript](Winding.pdf) · [LaTeX](Winding.tex) · [Metadata](result.json) · [Citation](CITATION.cff)

## Original question

Buckley and Feldheim, [The winding of stationary Gaussian processes](https://doi.org/10.1007/s00440-017-0816-7), Probability Theory and Related Fields 172 (2018), 583–614, end of §2.1, third question in print and second in [arXiv:1606.08208](https://arxiv.org/abs/1606.08208). They ask for the converse of Theorem 4. Does every spectral atom imply quadratic winding variance?

## Answer and scope

No. For a centered, unit-variance proper complex stationary Gaussian process with nondegenerate spectrum and finite second spectral moment, a positive quadratic coefficient occurs **exactly** when some atom lies away from the spectral mean. A mixture of an atom at zero and the uniform law on [-1,1] has entire paths and asymptotically linear winding variance. This exception concerns the horizontal argument increment discussed in [Feldheim, arXiv:1309.2111, Remark 1.5](https://arxiv.org/abs/1309.2111). The zero count in a strip is a different question.

The counterexample in the smooth case also follows from Buckley and Feldheim's own Proposition 4.1. The manuscript derives a chaos expansion, a convolution formula for the quadratic coefficient, the limiting random variable and an exact linear-variance criterion. The extended variance identity holds under a finite first absolute spectral moment. The long-time assertions then require local integrability of the specified kernel.

Run python3 check.py for finite exact convolution identities. The tests are algebraic checks and do not replace the proofs.

Search terms include Buckley Feldheim converse Theorem 4, complex stationary Gaussian process, spectral atom at the mean, Gaussian analytic functions, mean motion, continuous argument increment, winding variance and Wiener chaos expansion.
