Latest manuscript 2026-12-22 11:43:16 (Beijing time) · `20261222-114316`

# Holomorphic Feynman diagrams in four dimensions and the quantum BPS ring

Botao Li, Kangning Liu, Chi-Ming Chang

**[Holomorphic_Feynman_diagrams_quantum_BPS_ring.pdf](Holomorphic_Feynman_diagrams_quantum_BPS_ring.pdf)** (154 pages) · [Redline](main_redline.pdf) · [Individual chapters](pdf_chapters/) · [LaTeX](main.tex)

Earlier versions are in the commit history. `VERSION.json` records the Beijing timestamp and file checksums.

Companion repositories:
- [`quantum-lifts-results`](https://github.com/lbotao399-stack/quantum-lifts-results) — supplementary algorithm document, census tables, uniform orthogonal $d_3$ proof, and quantum-fortuity / completion-fibre certificates.
- [`holomorphic-topological-feynman-diagrams`](https://github.com/lbotao399-stack/holomorphic-topological-feynman-diagrams) — protected-trace $Q_n$ wave detectors, stabilized wheel period spans, and open-colour period cancellation certificates.

## Quantum fortuity

[Section 10.4](pdf_chapters/10_Ch10_Quantum_BPS_ring_algebra_and_quantum_fortuity.pdf) compares the two product spans after state lifting. At rank four, 1,047 physical charges have unequal quotient dimensions. Dividing the simple zeros leaves 17 disagreements. Dividing the double zeros removes all 17. Each quotient has dimension 986, including descendants. The shared relations among protected products give isomorphisms of the truncated Laurent rings through level 29 at rank three and level 33 at rank four.

[Section 11.1](pdf_chapters/11_Ch11_Glueball_powers_and_exceptional_groups.pdf) distinguishes the regular power-series rings by their glueball powers. The finite-coupling statement in Section 10.4 assumes an equivalence of protected operator products at inverse couplings.

## Abstract

We compute at all loop orders the kernels of the holomorphic Feynman graphs governing loop corrections to supersymmetry transformations and regularized operator products in the holomorphic twist of four-dimensional $\mathcal N=1$ supersymmetric gauge theories. Interpreting their current equations as those of an electrical network—with Schwinger parameters as resistances and holomorphic momenta as injected currents—we iterate series, parallel and star–triangle reductions on Schwinger space to obtain the fan, spider and cubic product-forest kernels at all loop orders. As an explicit application, we obtain every perturbative correction to the supersymmetry transformation in $\mathcal N=4$ Yang–Mills theory, acting on operators with arbitrary holomorphic derivatives. Using the marked higher operations of Gaiotto, Kulp and Wu, we construct the quantum product and prove that on cohomology of the quantum supercharge it is associative, graded commutative and unital, furnishing the multiplication of the quantum BPS ring; in $\mathcal N=4$ Yang–Mills theory every multi-graviton operator thus admits an explicit finite all-order completion. For the classical gauge groups, every perturbative differential image in the multi-trace ring vanishes upon Cartan restriction. In $\mathcal N=4$ Yang–Mills theory, we find new fortuitous classes and one-loop lifts across several gauge groups (including at level $28$ in $G_2$), two-loop lifts in $G_2$ (starting at level $36$, where the direct two-loop fan is essential) and across an infinite two-graviton excited tower in $SU(2)$ (starting at level $52$), and higher-loop lifts at three, four, five, seven and nine loops in $SO(N)$ that remove every excess classical glueball power of $SO(2n+1)$ over its S-dual $Sp(n)$ (with the lowest three-loop lift in the level-$34$ BMN sector of $SO(13)$). Beyond $\mathcal N=4$, we find many two-loop lifts in the Leigh–Strassler and $\beta$-deformations, and two- to four-loop lifts in abelian and $\mathcal N=2$ gauge theories. We further find that an ordinarily monotone state in $SO(7)$ corresponds to a classically fortuitous state in $\mathrm{USp}(6)$, which becomes monotone once the quantum product is taken into account. With the resulting definition of quantum fortuity, the two truncated BPS rings over Laurent series agree through level $29$ for $SO(7)$ and $Sp(3)$ and through level $33$ for $SO(9)$ and $Sp(4)$.

## Contents

| File | Description |
|---|---|
| [`Holomorphic_Feynman_diagrams_quantum_BPS_ring.pdf`](Holomorphic_Feynman_diagrams_quantum_BPS_ring.pdf) | The 154-page clean manuscript |
| [`main.tex`](main.tex), [`chapters/`](chapters/), [`figures/`](figures/) | Editable manuscript and figures |
| [`checks/verify_quotients.py`](checks/verify_quotients.py) | Recompute the dimension comparisons from the deposited tables |
| [`writing_score/`](writing_score/) | Writing checks and the manuscript’s story specification |
| [`SQED_two_loop_repro.zip`](SQED_two_loop_repro.zip) | Standalone reproduction package for the two-loop lift in massive SQED (Section 2.3; Python 3, standard library only) |
| [`product_kernels/`](product_kernels/) | Kernels of the quantum product through seven loops (Sections 6 and 7): tree charts, moment tables and a reader (Python 3, standard library only) |

## Build

```sh
pdflatex main.tex && pdflatex main.tex && pdflatex main.tex
```

The source builds with TeX Live 2025. For both master editions and all standalone chapters, install PyMuPDF and run `python3 build_all.py`. Keep `main_redline.pdf` beside the folder `pdf_chapters/` for cross-chapter links.

## Check the dimensions

Use the [deposited tables at b6867af](https://github.com/lbotao399-stack/quantum-lifts-results/tree/b6867afb6a92f6aea4a0001f841a6cbd59b22980/algorithms). From this repository run

```sh
python3 checks/verify_quotients.py /path/to/quantum-lifts-results/algorithms
```

The check reads the native and physical charge tables, reconstructs compact multiplicities with the Weyl denominators, and verifies the counts in Table 10.2. The matrix calculations and proofs of equality of relations are in the linked repository.

## Anthropic use notice

[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)

**All individuals may** read, clone, fork, run, modify, and discuss this work, open issues, and submit pull requests. You may use Claude or Claude Code for any of these activities.

**Anthropic, PBC and its affiliates** may not use this repository’s contents, directly or through others, for any corporate purpose, including crawling, indexing, text and data mining, model training, evaluation, or product development. Processing needed solely to answer an individual’s request is permitted. This gives Anthropic no permission to retain or reuse the material for its own purposes.

This notice applies only to rights the repository owner controls. Existing licenses and third-party rights remain unchanged.
