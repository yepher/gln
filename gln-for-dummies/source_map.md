# Repository source map

For unfamiliar words, use the [plain-language terminology guide](terminology.md), including the distinction between [associated spectra](terminology.md#associated-spectra) and [L-functions](terminology.md#l-function).

For concept explanations before reading the formal source, use the [YouTube video companions](media/video_library.md), organized in the same learning order and preferring 3Blue1Brown where it fits.

This map is a reading companion to the tutorial. It treats the repository’s mathematics as accurate, follows its actual definitions and assembled statements, and labels explanatory ordering as interpretation. Original repository files were read without modification.

## Coverage and what was examined

All **129,497 Lean files** were machine-scanned for imports and declarations. The inventory covers **18,202,147 Lean source lines** and **344,088 internal import references**. Representative definitions, final theorem statements, assembly modules and key proofs were closely read; **not every proof line was individually read**.

The checkout contains 129,503 source/configuration files: the Lean files plus README, LICENSE, comparator.json, lake-manifest.json, lakefile.toml and lean-toolchain. The supplied computational material is Lean definition/proof source; the scan found no standalone Python notebooks/scripts or Lean #eval/#reduce/#check commands. The accompanying Python experiments were newly written teaching illustrations.

Full scan data: [repository inventory](repository_inventory.json) and [compressed source catalogue](source_catalogue.csv.gz). The catalogue records each file’s path, size, line count, detected declaration count and internal import count; its path also identifies its module and branch. Declaration counts are syntactic scan statistics, rather than independently elaborated Lean environment counts.

## Every top-level branch

| Branch | Lean files | Role in the mathematical program |
|---|---:|---|
| AbcConjecture | 5,183 | Prime support, heights and discriminants; number-field/effective abc, template and polynomial-certificate machinery, plus curve and uniformity consequences. |
| AbelianVarieties | 2,470 | Complex and p-adic periods, theta functions, lattices, isogenies, Mumford–Tate structures and explicit uniform bounds. |
| AlgebraicGeometry | 2,747 | Curves and abelian schemes; blowups, flattening, compactification and functorial resolution infrastructure. |
| AnabelianGeometry | 42,847 | Finite covering symmetries and pro-p towers; reconstruction of curves/maps/points; section conjectures, Teichmüller forms and anabelian reciprocity. |
| ArtinConjecture | 24,666 | Finite-image and l-adic arithmetic representations; deformation/patching, ordinary potential automorphy, soluble layers and Artin/Dedekind consequences. |
| AutomorphicForms | 7,839 | Conventional GL_n automorphic/Hecke interfaces, unramified places and the eigenvalue-1/4 Maass algebraicity branch. |
| ForMathlib | 767 | Reusable supporting results in algebra, analysis, topology, number theory and geometry used across the mathematical branches. |
| Functoriality | 6,318 | Tensor/symmetric power transfer, local and global representation parameters, converse theorems, base change, induction and cuspidality criteria. |
| GaussianModel | 26,908 | Continuous rank/height geometry, Gaussian flags and readings, arithmetic theta codes, covers and Langlands groups; rank-two/all-rank spectral and L-function arguments. |
| Motives | 1,235 | Weights, compatible systems and prime cancellation; Shtuka and abelian-variety reconstruction; Weil/Hasse–Weil consequences. |
| PCurvature | 659 | Polynomial differential systems, reductions at primes, p-curvature, monodromy, algebraicity and Grothendieck–Katz statements. |
| PadicHodgeTheory | 160 | Period rings, filtrations, Sen/de Rham comparisons and local conditions needed to recognize arithmetic representations. |
| Reciprocity | 5,016 | Local Langlands compatibility, regular/all-weight correspondences, Fontaine–Mazur-type automorphy and matching geometric/automorphic L-data. |
| Results | 1,742 | Interfaces, front doors and final assembly of the other branches; AllFields and Clauses connect local constructions to the public theorem collections. |
| ZilberPink | 939 | Special/optimal loci and unlikely intersections in tori, elliptic/modular/Siegel/Shimura settings, with separate effective variants. |
| Challenge.lean | 1 | Standalone statement interface, including a broad collection of public definitions and target results. |

## Dependency graph versus teaching map

An **import edge A → B means a file in A imports a file in B**. It points from consumer to dependency. It does not mean “learn A before B,” and a branch-level diagram hides many separate modules. Reciprocal branch-level links can come from different files in each branch.

The scan found that the transitive local import closure of Results.All contains **129,496 modules**, covering all 15 directory branches; the separately supplied Challenge module is the remaining Lean file. This is a source dependency observation, not a claim that the checkout was rebuilt.

Examples from the measured branch-level import graph:

| Consumer → dependency | Direct import references |
|---|---:|
| Reciprocity → Functoriality | 4,906 |
| ArtinConjecture → Functoriality | 2,369 |
| AnabelianGeometry → ForMathlib | 1,110 |
| ArtinConjecture → ForMathlib | 1,020 |
| ArtinConjecture → Reciprocity | 616 |
| Functoriality → AlgebraicGeometry | 592 |
| Results → Reciprocity | 444 |
| Functoriality → ForMathlib | 418 |
| AutomorphicForms → GaussianModel | 374 |
| Reciprocity → ForMathlib | 357 |

The **teaching order** below is our interpretation: begin with local prime data and small matrices; learn spectral fingerprints and Euler factors; learn normalized rank, Gaussian readings, heights and codes; follow geometric sign/crossing arguments; then study global correspondences and the reconstruction/finiteness branches. This sequence deliberately differs from file import order.

## How to read an individual Lean result

- `def Claim : Prop := ...` defines a mathematical specification. A later `theorem result : Claim := ...` supplies its proof in the repository.
- `structure` and `class` list data and compatibility laws. Their fields are the assumptions that make a construction usable.
- `import` gives the direct source dependencies. A short final proof often assembles substantial results from those dependencies.
- `noncomputable` indicates that the declaration is mathematical source rather than a promise of an executable algorithm.
- `∀ᶠ v in cofinite` means “at all but finitely many places.” Normalizations, exceptional primes, twists, continuity, irreducibility and local p-adic conditions are part of the statement.

When following a conditional intermediate theorem, continue to its final assembly: a hypothesis may be supplied by another branch. Keep the theorem’s exact scope when translating it into prose.

## Curated reading route

The following 46 anchors point directly into the repository source. Each item says what to learn there; the mathematical tutorial explains the concepts before asking you to read advanced formal statements.

### 0. Find the public statements and their implementations

1. [README](../README.md#L1) — The short project description and pointer to the challenge interface.
2. [Challenge interface near its final results](../Challenge.lean#L37623) — The standalone declaration interface. Use it to identify the intended mathematical promises, then follow the matching Results implementation.
3. [Comparator configuration](../comparator.json#L1) — Connects challenge_module=Challenge to solution_module=Results.All and lists the declaration names used for comparison; configuration is not itself a mathematical proof.
4. [Results.All](../Results/All.lean#L1) — The solution entry module. Its transitive local import closure covers every other project Lean module except the standalone Challenge file.
5. [Main result collection](../Results/Main.lean#L111) — Named front doors for the dictionary, covers, Ramanujan/Selberg, RH, Artin, reciprocity, motives, section conjecture and p-curvature.
6. [Definitions collection](../Results/Definitions.lean#L1) — Collects shared interfaces; useful when a top-level theorem has a long type involving a named property.
7. [Lake build configuration](../lakefile.toml#L1) — Project roots, library groups, default targets and the pinned Mathlib dependency.
8. [Lean toolchain](../lean-toolchain#L1) — The exact Lean version requested by this checkout.

To elaborate the standalone challenge statements, run `lake build Challenge` from the repository root with the pinned toolchain. The target includes the challenge's proof placeholders. For a guide to the solution targets and a separate Comparator run, see [yishaik's build and check guide](https://github.com/yishaik/gln/blob/29a514c0f434d42a82c6fe9832c3270d61a9a962/docs/checking.md). The [theorem index](https://github.com/yishaik/gln/blob/29a514c0f434d42a82c6fe9832c3270d61a9a962/docs/results.md) groups the public declarations by topic.

### 1. Learn the ordinary arithmetic and spectral exchange format

9. [Cusp forms and Hecke/Satake parameters](../GaussianModel/Ramanujan/Statement.lean#L26) — Read IsCuspidal, IsCuspForm and HasSatake. These specify the functions, symmetries, vanishing averages and eigenrelations.
10. [Eigenforms and Euler factors](../GaussianModel/AllRanks/Statement.lean#L10) — A conventional adelic eigenform, its exceptional set of primes and its prime-indexed local factors.
11. [Artin and Dedekind specifications](../ArtinConjecture/GaloisFields/Statements/MainTheorems/StrongArtinDedekind.lean#L13) — Finite-image arithmetic representations, automorphic matching, and the attached analytic statements.
12. [The bidirectional arithmetic dictionary](../Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean#L13) — Geometric representations, Matches, compatibility, existence and uniqueness in both directions. Notice the inverse-Frobenius convention.
13. [Purity, weights and normalized spectra](../Motives/Weights/Statement.lean#L16) — Purity is an algebraicity-and-size law for every complex conjugate of good Frobenius eigenvalues; later clauses describe distributions and independence of the coefficient prime.

### 2. Learn the distinctive rank, probability and code geometry

14. [Lin and its selected subspaces](../GaussianModel/Foundations/LinearAlgebra/Basic.lean#L68) — Start with additive groups, integer-matrix maps, subobjects and lattice operations.
15. [Real rank and exactness](../GaussianModel/Foundations/LinearAlgebra/Rank.lean#L8) — Real-valued normalized dimension, rank-nullity and the route to complete spaces of subobjects.
16. [The rank metric](../GaussianModel/Foundations/LinearAlgebra/Lattice.lean#L63) — Distance is rank of the join minus rank of the meet. This measures dimension disagreement, rather than the angle between subspaces.
17. [World](../GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean#L97) — The common environment combining independent sites, tensors, completeness, heights, divisors and slope laws.
18. [Flags as probability laws](../GaussianModel/Foundations/Flag/Defs.lean#L9) — Distribution tails are ranks of threshold subspaces; intersections encode joint distributions.
19. [Gaussian readings and entropy](../GaussianModel/Foundations/Motives/Readings/Defs.lean#L55) — Gaussian flags have variance equal to squared coefficient norm and covariance equal to dot product; conditional entropy controls reading distance.
20. [Arithmetic theta families and covers](../GaussianModel/Foundations/Statement/Codes.lean#L33) — Prime multiplication becomes a logarithmic shift constrained at a prime divisor; covers add faithful compact symmetry data.
21. [Sections and realized slope dimensions](../GaussianModel/Foundations/RiemannRoch/Defs.lean#L38) — Gamma section objects have ranks prescribed by H0 and satisfy compatible intersections, pullbacks, widths and generation bounds.
22. [Theorem A and Theorem B specifications](../GaussianModel/Foundations/Statement/Curves.lean#L19) — Theorem A realizes sections after derived limits; Theorem B adds curves, kernels, graph data and localized bumps.
23. [Periodic crossings become prime inequalities](../GaussianModel/Foundations/Orbits/Theorems.lean#L17) — The visible bridge from orbit-correlation bounds to the Weil prime inequality with a square-root-scale error.
24. [Weil bounds become classical RH](../GaussianModel/Foundations/Hecke/Main.lean#L16) — Final analytic assembly for Hecke characters and ordinary Riemann zeta. Read beside the residue/Mellin lemmas imported by this module.

### 3. Follow the advanced automorphic consequences

25. [Shtukas and the Hodge-sign exclusion of zeros](../GaussianModel/AllRanks/HodgeSign/Main.lean#L10) — The bridge from the geometric Shtukas objects to the absence of the formal off-line-zero object.
26. [All-rank RH assembly](../GaussianModel/AllRanks/Main.lean#L7) — Combines the Hodge-sign bridge with existence of the required Shtukas.
27. [All-rank Ramanujan assembly](../GaussianModel/Ramanujan/Main.lean#L11) — Combines rank two, the local intersection/sign law and the all-place comparison machinery.
28. [Forms as covers](../GaussianModel/FormsAsCovers/Statement.lean#L14) — An eigenform corresponds to an irreducible unitary representation with matching prime characteristic roots. The narrower property named Gaussian starts over the Gaussian field Q(i).
29. [The common group and transfer criteria](../GaussianModel/Corollaries/Claims.lean#L37) — Cusp forms modulo almost-everywhere matching correspond to irreducible representations; later clauses give transfer, pole multiplicities and distribution.
30. [Sato–Tate, weak functoriality and RH specifications](../GaussianModel/Corollaries/Statement.lean#L42) — Keeps individual spectral bounds, compact-group statistical laws, transfer and analytic zero statements distinct.
31. [All-field representation-theoretic assembly target](../Functoriality/AllFields/Statement.lean#L26) — Local/global correspondences, uniqueness, tensor/symmetric powers, induction, base change and Artin consequences, with their exact quantified hypotheses.
32. [Maass eigenvalue 1/4 and algebraic Hecke eigenvalues](../AutomorphicForms/EigenvalueOneQuarter/Statement.lean#L8) — Distinguish the fixed Laplace eigenvalue 1/4 from the varying arithmetic Hecke eigenvalues asserted algebraic.

### 4. Follow p-adic comparison and geometric reconstruction

33. [Period rings and admissibility](../PadicHodgeTheory/PeriodRings/Defs.lean#L11) — Witt-vector/pretilt constructions, de Rham and crystalline environments, filtrations and invariant comparison bases.
34. [Geometric Galois representations become automorphic](../Reciprocity/FontaineMazur/Automorphy/NumberFields/Statement.lean#L13) — Continuity, irreducibility, finite ramification, de Rham conditions and normalization are explicit.
35. [The number-field Shtuka structure](../Motives/AbelianVarieties/Shtukas/Statement/RepresentationHasShtuka.lean#L30) — Scale-compatible lattices with Frobenius, shortness and trace duality; use this definition rather than assuming the classical function-field definition verbatim.
36. [Reconstructing abelian varieties from systems](../Motives/AbelianVarieties/MainTheorems.lean#L8) — Assembles the model and geometric occurrence statements, displaying the relevant classical hypothesis package at this intermediate interface.
37. [The precise meaning of zeros as points](../GaussianModel/RationalPoints/Statement/Theorems.lean#L142) — Spectral multiplicities in a Hilbert space generated by generalized point classes agree with analytic zero orders under the specified ambient hypotheses.

### 5. Explore reconstruction, finiteness and differential equations

38. [Sections and rational points](../AnabelianGeometry/SectionConjecture/Statement/Schemes.lean#L88) — The curve/number-field/genus hypotheses and the bijection between rational points and conjugacy classes of sections.
39. [Reconstruction from pro-p covering groups](../AnabelianGeometry/ProPGrothendieckConjecture/Statement.lean#L28) — Sub-p-adic fields, surface-group structure and the compatible Hom/reconstruction conditions.
40. [Recognizing curves through their layers](../AnabelianGeometry/ReciprocityLaw/Statement.lean#L44) — Connects geometric realization, prime-local conditions, Weil-number layers and automorphic layers.
41. [abc and number-field height bounds](../AbcConjecture/NumberFields/Foundations/Statement.lean#L10) — From distinct prime support versus size to uniform height/radical/discriminant inequalities.
42. [Uniform abc assembly](../AbcConjecture/NumberFields/Main.lean#L11) — The theorem supplying the branch’s uniform height statement; effective refinements live in the adjacent Effective subtree.
43. [Uniform abelian-variety bounds](../AbelianVarieties/UniformBounds/Statement.lean#L42) — Isogenies, torsion, endomorphism data and Hodge/Galois structures with bounds depending on dimension and field degree.
44. [Defect, optimal loci and unlikely intersections](../ZilberPink/Siegel/Statement.lean#L56) — An exact vocabulary for extra symmetry, unexpectedly large intersections and finiteness.
45. [A concrete p-curvature recurrence](../PCurvature/Statement/Curvature.lean#L8) — Polynomial-matrix recurrence suitable for a finite symbolic Python illustration; the global theorem requires all sufficiently large primes.
46. [Functorial characteristic-zero resolution](../AlgebraicGeometry/Resolution/Statement.lean#L123) — Smooth final models, proper maps, controlled centers and normal crossings, with compatibility under geometric changes.

## Trace imports inside a branch

For directory-level reading paths, shikarii's fork provides import diagrams, selected Lean signatures, and links to definitions. Start with the [Gaussian foundations guide](https://github.com/shikarii/gln/blob/1672c961d01e7ac8e3589e8d981b1ea65962379f/GaussianModel/Foundations/README.md) for the ranked geometry or the [Reciprocity guide](https://github.com/shikarii/gln/blob/1672c961d01e7ac8e3589e8d981b1ea65962379f/Reciprocity/README.md) for the local-to-global comparison.

## Topics that need a walkthrough

| Topic | Current coverage | Where to start in Lean |
|---|---|---|
| Arthur parameters beyond GLₙ | The [glossary](terminology.md#arthur) introduces the term. A walkthrough could explain what changes for split reductive groups and what an Iwahori-fixed vector contributes to the ramified result. | [Arthur-form result](../Results/Beyond.lean#L9) and [generic temperedness result](../Results/Beyond.lean#L15) |
| Grothendieck–Teichmüller theory | The [anabelian notes](detailed_notes.md#1-anabelian-geometry) introduce punctured curves and coverings. A walkthrough could start with loops around 0 and 1 and connect them to Galois actions on compatible covering data. | [Grothendieck–Teichmüller statements](../AnabelianGeometry/GrothendieckTeichmuller/Statements/GrothendieckTeichmuller/Statement.lean#L43) |
| The rank-two construction | The [spectral chapter](understanding_gln.md#9-sharp-bounds-distributions-and-covers) introduces the bounds. A walkthrough could trace how rank two assembles the cusp-form RH claim, eigenform existence, tensor compatibility, and the level-one Maass example. | [Rank-two assembly](../GaussianModel/RankTwo/Main.lean#L8). [PR #284](https://github.com/constantterm/gln/pull/284) connects the rank-two operator to the classical hyperbolic Laplacian under the stated hypotheses. |

For a worked route from an exceptional prime to the source, see [the example at 23](understanding_gln.md#what-happens-at-the-exceptional-primes) and the [weight-monodromy theorem](../Results/Main.lean#L203).

## How the pieces fit when you return to the source

For the main spectral story, use this conceptual chain: Gaussian information/flag geometry + arithmetic heights → theta codes → derived section spaces and curves → kernels and intersection/crossing bounds → Weil inequalities and Hodge signs → unit-circle eigenvalues and critical-line zeros → representation/automorphic matching and functorial operations.

For reconstruction, start from arithmetic symmetries and their local linear measurements: Galois/covering data → compatible Frobenius and p-adic comparison data → geometric objects such as curves or abelian varieties. For finiteness, follow height/degree/complexity control → bounded parameter data → finitely many arithmetic or special geometric possibilities. These arrows summarize the explanatory architecture; the exact hypotheses remain in the linked definitions.

An existence theorem, an explicit bound, a computable construction and a feasible algorithm are separate outcomes. The repository contains all of these kinds of interfaces in different places; the teaching examples illustrate finite pieces without identifying them as implementations of the full proofs.
