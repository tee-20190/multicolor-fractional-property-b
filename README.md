# A Uniform Lower Bound for Fractional, Multicolour, Panchromatic, and Equitable Hypergraph Colouring

Thomas Shanahan · [ORCID 0009-0002-8914-5603](https://orcid.org/0009-0002-8914-5603)

Archived release [v1.0.0](https://github.com/tee-20190/multicolor-fractional-property-b/releases/tag/v1.0.0) · DOI [10.5281/zenodo.25735690](https://doi.org/10.5281/zenodo.25735690) · commit `cdc9a5c51c77732421c19d93d6103dea8fcb2e25`

Each vertex receives a subset of colours. Every edge must have empty common intersection. The paper treats uniform palettes through the tenth root of the edge size and studies panchromatic and equitable variants.

[Read the manuscript](paper.md) · [LaTeX source](src/paper.tex) · [Verification guide](code/VERIFICATION_README.md) · [Lean status](lean/README.md)

## Reproduce the finite checks

Use Python 3.10 or later with the standard library. From the repository root run

~~~sh
cd code
python -B -S verify_multicolour.py
python -B -S -O verify_multicolour.py
~~~

The runner checks the file manifest before replaying the suite. Keep the directory free of extra files. The verification guide explains the computations and their scope.

## Authorship and reuse

Thomas Shanahan directed this research. AI systems assisted with mathematical arguments, drafting, verification programs and error checking. The manuscript has not been peer reviewed. Computational checks cover selected finite instances and identities.

Code is licensed under MIT. Documentation and data are licensed under CC BY 4.0. The manuscript is copyright Thomas Shanahan, all rights reserved. See [LICENSE](LICENSE), [LICENSE-DATA](LICENSE-DATA) and [LICENSE-MANUSCRIPT](LICENSE-MANUSCRIPT).
