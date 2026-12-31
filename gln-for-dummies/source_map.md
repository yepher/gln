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

The following 46 anchors point directly into the original, unchanged checkout. Each item says what to learn there; the mathematical tutorial explains the concepts before asking you to read advanced formal statements.

### 0. Find the public statements and their implementations

1. [README](/Users/chriswilson/yephworking/github/gln/README.md:1) — The short project description and pointer to the challenge interface.
2. [Challenge interface near its final results](/Users/chriswilson/yephworking/github/gln/Challenge.lean:37623) — The standalone declaration interface. Use it to identify the intended mathematical promises, then follow the matching Results implementation.
3. [Comparator configuration](/Users/chriswilson/yephworking/github/gln/comparator.json:1) — Connects challenge_module=Challenge to solution_module=Results.All and lists the declaration names used for comparison; configuration is not itself a mathematical proof.
4. [Results.All](/Users/chriswilson/yephworking/github/gln/Results/All.lean:1) — The solution entry module. Its transitive local import closure covers every other project Lean module except the standalone Challenge file.
5. [Main result collection](/Users/chriswilson/yephworking/github/gln/Results/Main.lean:111) — Named front doors for the dictionary, covers, Ramanujan/Selberg, RH, Artin, reciprocity, motives, section conjecture and p-curvature.
6. [Definitions collection](/Users/chriswilson/yephworking/github/gln/Results/Definitions.lean:1) — Collects shared interfaces; useful when a top-level theorem has a long type involving a named property.
7. [Lake build configuration](/Users/chriswilson/yephworking/github/gln/lakefile.toml:1) — Project roots, library groups, default targets and the pinned Mathlib dependency.
8. [Lean toolchain](/Users/chriswilson/yephworking/github/gln/lean-toolchain:1) — The exact Lean version requested by this checkout.

### 1. Learn the ordinary arithmetic and spectral exchange format

9. [Cusp forms and Hecke/Satake parameters](/Users/chriswilson/yephworking/github/gln/GaussianModel/Ramanujan/Statement.lean:26) — Read IsCuspidal, IsCuspForm and HasSatake. These specify the functions, symmetries, vanishing averages and eigenrelations.
10. [Eigenforms and Euler factors](/Users/chriswilson/yephworking/github/gln/GaussianModel/AllRanks/Statement.lean:10) — A conventional adelic eigenform, its exceptional set of primes and its prime-indexed local factors.
11. [Artin and Dedekind specifications](/Users/chriswilson/yephworking/github/gln/ArtinConjecture/GaloisFields/Statements/MainTheorems/StrongArtinDedekind.lean:13) — Finite-image arithmetic representations, automorphic matching, and the attached analytic statements.
12. [The bidirectional arithmetic dictionary](/Users/chriswilson/yephworking/github/gln/Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean:13) — Geometric representations, Matches, compatibility, existence and uniqueness in both directions. Notice the inverse-Frobenius convention.
13. [Purity, weights and normalized spectra](/Users/chriswilson/yephworking/github/gln/Motives/Weights/Statement.lean:16) — Purity is an algebraicity-and-size law for every complex conjugate of good Frobenius eigenvalues; later clauses describe distributions and independence of the coefficient prime.

### 2. Learn the distinctive rank, probability and code geometry

14. [Lin and its selected subspaces](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/LinearAlgebra/Basic.lean:68) — Start with additive groups, integer-matrix maps, subobjects and lattice operations.
15. [Real rank and exactness](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/LinearAlgebra/Rank.lean:8) — Real-valued normalized dimension, rank-nullity and the route to complete spaces of subobjects.
16. [The rank metric](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/LinearAlgebra/Lattice.lean:63) — Distance is rank of the join minus rank of the meet. This measures dimension disagreement, rather than the angle between subspaces.
17. [World](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean:97) — The common environment combining independent sites, tensors, completeness, heights, divisors and slope laws.
18. [Flags as probability laws](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Flag/Defs.lean:9) — Distribution tails are ranks of threshold subspaces; intersections encode joint distributions.
19. [Gaussian readings and entropy](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Motives/Readings/Defs.lean:55) — Gaussian flags have variance equal to squared coefficient norm and covariance equal to dot product; conditional entropy controls reading distance.
20. [Arithmetic theta families and covers](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Statement/Codes.lean:33) — Prime multiplication becomes a logarithmic shift constrained at a prime divisor; covers add faithful compact symmetry data.
21. [Sections and realized slope dimensions](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/RiemannRoch/Defs.lean:38) — Gamma section objects have ranks prescribed by H0 and satisfy compatible intersections, pullbacks, widths and generation bounds.
22. [Theorem A and Theorem B specifications](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Statement/Curves.lean:19) — Theorem A realizes sections after derived limits; Theorem B adds curves, kernels, graph data and localized bumps.
23. [Periodic crossings become prime inequalities](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Orbits/Theorems.lean:17) — The visible bridge from orbit-correlation bounds to the Weil prime inequality with a square-root-scale error.
24. [Weil bounds become classical RH](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Hecke/Main.lean:16) — Final analytic assembly for Hecke characters and ordinary Riemann zeta. Read beside the residue/Mellin lemmas imported by this module.

### 3. Follow the advanced automorphic consequences

25. [Shtukas and the Hodge-sign exclusion of zeros](/Users/chriswilson/yephworking/github/gln/GaussianModel/AllRanks/HodgeSign/Main.lean:10) — The bridge from the geometric Shtukas objects to the absence of the formal off-line-zero object.
26. [All-rank RH assembly](/Users/chriswilson/yephworking/github/gln/GaussianModel/AllRanks/Main.lean:7) — Combines the Hodge-sign bridge with existence of the required Shtukas.
27. [All-rank Ramanujan assembly](/Users/chriswilson/yephworking/github/gln/GaussianModel/Ramanujan/Main.lean:11) — Combines rank two, the local intersection/sign law and the all-place comparison machinery.
28. [Forms as covers](/Users/chriswilson/yephworking/github/gln/GaussianModel/FormsAsCovers/Statement.lean:14) — An eigenform corresponds to an irreducible unitary representation with matching prime characteristic roots. The narrower property named Gaussian starts over the Gaussian field Q(i).
29. [The common group and transfer criteria](/Users/chriswilson/yephworking/github/gln/GaussianModel/Corollaries/Claims.lean:37) — Cusp forms modulo almost-everywhere matching correspond to irreducible representations; later clauses give transfer, pole multiplicities and distribution.
30. [Sato–Tate, weak functoriality and RH specifications](/Users/chriswilson/yephworking/github/gln/GaussianModel/Corollaries/Statement.lean:42) — Keeps individual spectral bounds, compact-group statistical laws, transfer and analytic zero statements distinct.
31. [All-field representation-theoretic assembly target](/Users/chriswilson/yephworking/github/gln/Functoriality/AllFields/Statement.lean:26) — Local/global correspondences, uniqueness, tensor/symmetric powers, induction, base change and Artin consequences, with their exact quantified hypotheses.
32. [Maass eigenvalue 1/4 and algebraic Hecke eigenvalues](/Users/chriswilson/yephworking/github/gln/AutomorphicForms/EigenvalueOneQuarter/Statement.lean:8) — Distinguish the fixed Laplace eigenvalue 1/4 from the varying arithmetic Hecke eigenvalues asserted algebraic.

### 4. Follow p-adic comparison and geometric reconstruction

33. [Period rings and admissibility](/Users/chriswilson/yephworking/github/gln/PadicHodgeTheory/PeriodRings/Defs.lean:11) — Witt-vector/pretilt constructions, de Rham and crystalline environments, filtrations and invariant comparison bases.
34. [Geometric Galois representations become automorphic](/Users/chriswilson/yephworking/github/gln/Reciprocity/FontaineMazur/Automorphy/NumberFields/Statement.lean:13) — Continuity, irreducibility, finite ramification, de Rham conditions and normalization are explicit.
35. [The number-field Shtuka structure](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/Shtukas/Statement/RepresentationHasShtuka.lean:30) — Scale-compatible lattices with Frobenius, shortness and trace duality; use this definition rather than assuming the classical function-field definition verbatim.
36. [Reconstructing abelian varieties from systems](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/MainTheorems.lean:8) — Assembles the model and geometric occurrence statements, displaying the relevant classical hypothesis package at this intermediate interface.
37. [The precise meaning of zeros as points](/Users/chriswilson/yephworking/github/gln/GaussianModel/RationalPoints/Statement/Theorems.lean:142) — Spectral multiplicities in a Hilbert space generated by generalized point classes agree with analytic zero orders under the specified ambient hypotheses.

### 5. Explore reconstruction, finiteness and differential equations

38. [Sections and rational points](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/SectionConjecture/Statement/Schemes.lean:88) — The curve/number-field/genus hypotheses and the bijection between rational points and conjugacy classes of sections.
39. [Reconstruction from pro-p covering groups](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/ProPGrothendieckConjecture/Statement.lean:28) — Sub-p-adic fields, surface-group structure and the compatible Hom/reconstruction conditions.
40. [Recognizing curves through their layers](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/ReciprocityLaw/Statement.lean:44) — Connects geometric realization, prime-local conditions, Weil-number layers and automorphic layers.
41. [abc and number-field height bounds](/Users/chriswilson/yephworking/github/gln/AbcConjecture/NumberFields/Foundations/Statement.lean:10) — From distinct prime support versus size to uniform height/radical/discriminant inequalities.
42. [Uniform abc assembly](/Users/chriswilson/yephworking/github/gln/AbcConjecture/NumberFields/Main.lean:11) — The theorem supplying the branch’s uniform height statement; effective refinements live in the adjacent Effective subtree.
43. [Uniform abelian-variety bounds](/Users/chriswilson/yephworking/github/gln/AbelianVarieties/UniformBounds/Statement.lean:42) — Isogenies, torsion, endomorphism data and Hodge/Galois structures with bounds depending on dimension and field degree.
44. [Defect, optimal loci and unlikely intersections](/Users/chriswilson/yephworking/github/gln/ZilberPink/Siegel/Statement.lean:56) — An exact vocabulary for extra symmetry, unexpectedly large intersections and finiteness.
45. [A concrete p-curvature recurrence](/Users/chriswilson/yephworking/github/gln/PCurvature/Statement/Curvature.lean:8) — Polynomial-matrix recurrence suitable for a finite symbolic Python illustration; the global theorem requires all sufficiently large primes.
46. [Functorial characteristic-zero resolution](/Users/chriswilson/yephworking/github/gln/AlgebraicGeometry/Resolution/Statement.lean:123) — Smooth final models, proper maps, controlled centers and normal crossings, with compatibility under geometric changes.

## How the pieces fit when you return to the source

For the main spectral story, use this conceptual chain: Gaussian information/flag geometry + arithmetic heights → theta codes → derived section spaces and curves → kernels and intersection/crossing bounds → Weil inequalities and Hodge signs → unit-circle eigenvalues and critical-line zeros → representation/automorphic matching and functorial operations.

For reconstruction, start from arithmetic symmetries and their local linear measurements: Galois/covering data → compatible Frobenius and p-adic comparison data → geometric objects such as curves or abelian varieties. For finiteness, follow height/degree/complexity control → bounded parameter data → finitely many arithmetic or special geometric possibilities. These arrows summarize the explanatory architecture; the exact hypotheses remain in the linked definitions.

An existence theorem, an explicit bound, a computable construction and a feasible algorithm are separate outcomes. The repository contains all of these kinds of interfaces in different places; the teaching examples illustrate finite pieces without identifying them as implementations of the full proofs.
