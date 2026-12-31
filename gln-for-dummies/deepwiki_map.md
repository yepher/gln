# DeepWiki map: gln for dummies

This is the human-readable page and source map for the gln learning wiki. Its matching generation configuration is [`.devin/wiki.json`](../.devin/wiki.json), located at the repository root. The Markdown map supplies portable navigation and editorial context; the JSON supplies DeepWiki's explicit page hierarchy.

DeepWiki reads `repo_notes` and `pages` from that JSON. Each configured page has a title, purpose, and optional parent. This plan contains **28 pages**, within the documented 30-page limit. [Official configuration documentation](https://docs.devin.ai/work-with-devin/deepwiki#steering-deepwiki).

## Audience and mathematical stance

Write for an experienced software and data engineer who wants to understand the mathematics from first principles. Assume the repository's mathematics is accurate. Explain what it says, how the objects connect, what the proofs construct, and what follows if the theory is correct.

Use five explicit evidence labels: **Background**, **Repository result**, **Teaching example**, **Interpretation**, and **Deduction**. Preserve the distinction between an intermediate conditional theorem and a final assembly supplying its inputs. Engineering analogies should illuminate definitions without replacing them.

The initial full-tree scan recorded 129,497 Lean files and 18,202,147 lines. This measures structural coverage; it does not claim a close reading or rebuild of every proof. The wiki should explain every mathematical branch using carefully selected definitions, statements, proof spines, and assemblies.

## Existing learning material

- [Terminology and notation](terminology.md): beginner definitions, examples, and stable anchors for unfamiliar terms.
- [Main guide](understanding_gln.md): continuous first-principles narrative.
- [YouTube video companions](media/video_library.md): verified background lectures grouped by concept and linked back to the guide.
- [Source map](source_map.md): curated reading route and measured import information.
- [Detailed notes](detailed_notes.md): additional hypotheses, definitions, and proof architecture.
- [Executed notebook](examples.ipynb) and [standard-library Python](examples.py): newly created teaching computations.
- [Interactive normalization example](frobenius-scales.html) and [static figures](figures/): supporting illustrations.
- [Initial repository inventory](repository_inventory.json): measured source-tree metadata.

The Python demonstrations are educational additions. They are not extracted algorithms for the advanced theorems. ZIP/audio/rendering assets are downloads or illustrations, rather than primary mathematical evidence.

## Planned sidebar

The titles and nesting below match `pages` in the JSON configuration. These are planned generated wiki pages, not claims that a hosted wiki already exists.

- gln for dummies: overview
  - Terminology and notation
  - Reading Lean definitions and proof assemblies
  - Computational first principles
  - Arithmetic and spectral dictionary
    - Galois representations, Frobenius, and weights
    - Automorphic forms, Hecke operators, and Satake parameters
    - L-functions, completion, and spectral statistics
  - Gaussian geometry and the RH mechanism
    - Real-valued rank, flags, and Gaussian readings
    - Height, slopes, and Riemann-Roch realization
    - Theta codes, logarithmic flows, and covers
    - Crossing bounds, Weil inequalities, and classical RH
    - Shtukas, Hodge signs, and all-rank bounds
  - Reciprocity and functoriality
    - Artin representations, deformation, and patching
    - Local-global reciprocity and p-adic comparison
    - Functoriality, Langlands groups, and Arthur parameters
  - Geometry and reconstruction
    - Motives, compatible systems, and abelian-variety reconstruction
    - Anabelian geometry, sections, and covering towers
    - p-curvature, monodromy, and algebraic differential equations
    - Blowups, flattening, and characteristic-zero resolution
  - Heights, finiteness, and special loci
    - abc, radicals, and effective height bounds
    - Periods, isogenies, and Mumford-Tate structures
    - Zilber-Pink and unlikely intersections
  - Results, implications, and further reading

## Conceptual mathematical map

This diagram shows mathematical relationships, not source-import direction. Each arrow summarizes a family of statements with hypotheses.

```mermaid
flowchart TD
  P[Equations and prime observations] --> F[Frobenius polynomials and weights]
  F <-->|reciprocity| A[Hecke and automorphic spectra]
  F --> L[Local factors and completed L-functions]
  A --> L
  R[Real rank, Gaussian readings, and sites] --> H[Height and slopes]
  H --> C[Theta codes, logarithmic flows, and covers]
  C --> S[Realized sections and profile kernels]
  S --> X[Crossing budgets]
  X --> W[Weil inequalities and classical RH]
  S --> K[Shtukas and Hodge signs]
  K --> V[All-rank RH and spectral bounds]
  C --> A
  A --> T[Tensor operations and functorial transfers]
  F --> G[Geometric recognition and reconstruction]
  G --> B[Abelian varieties and motives]
  G --> N[Curves, sections, and covering towers]
  D[p-curvature across primes] --> M[Algebraicity and finite monodromy]
  E[Height, period, and degree bounds] --> U[Finiteness and unlikely intersections]
```

## Page purposes and primary sources

Paths below are relative to this Markdown file for navigation, and relative to the repository root in the JSON purpose strings. Existing source files remain the authority for exact theorem types and proof status.

### 01. gln for dummies: overview

Introduce the mathematical program from first principles for an experienced software and data engineer. Explain equations, arithmetic symmetries, prime-indexed characteristic polynomials, automorphic spectra, and geometric reconstruction. Give a learning route and separate repository results from explanatory interpretation.

Primary sources:

- [README.md](../README.md)
- [Results/All.lean](../Results/All.lean)
- [Results/Main.lean](../Results/Main.lean)
- [gln-for-dummies/understanding_gln.md](understanding_gln.md)

### 02. Terminology and notation

Provide a plain-language, cross-linked dictionary for readers without a mathematics degree. Start with associated spectra and L-functions, explain a small matrix and the point-count-to-Euler-factor chain, then cover notation and the guide’s arithmetic, spectral, probability, geometric and proof vocabulary. Preserve overloaded-term distinctions and the repository-specific definitions.

Primary sources:

- [gln-for-dummies/terminology.md](terminology.md)
- [gln-for-dummies/understanding_gln.md](understanding_gln.md)
- [Results/Clauses/Defs/Statement.lean](../Results/Clauses/Defs/Statement.lean)

### 03. Reading Lean definitions and proof assemblies

Explain the repository layout, propositions versus supplied theorems, structures and hypotheses, noncomputable definitions, imports, and final assembly. Connect Challenge to Results through comparator.json. Explain ForMathlib and the pinned Lean/Mathlib build environment. Distinguish the measured import graph from the teaching order.

Primary sources:

- [Challenge.lean](../Challenge.lean)
- [comparator.json](../comparator.json)
- [lakefile.toml](../lakefile.toml)
- [lean-toolchain](../lean-toolchain)
- [ForMathlib](../ForMathlib/)
- [gln-for-dummies/source_map.md](source_map.md)

### 04. Computational first principles

Walk through the standard-library Python examples and executed notebook: root counts, elliptic point counts, Fourier modes, Frobenius roots, tensor eigenvalues, Gaussian readings, flags, p-adic convergence, covers, and p-curvature. Use E: y^2=x^3-x+1 and p=5 as the running example. State which calculations are illustrative and which are exact finite checks.

Primary sources:

- [gln-for-dummies/examples.py](examples.py)
- [gln-for-dummies/examples.ipynb](examples.ipynb)
- [gln-for-dummies/experiments.json](experiments.json)
- [gln-for-dummies/media/video_library.md](media/video_library.md)
- [gln-for-dummies/figures](figures/)

### 05. Arithmetic and spectral dictionary

Develop the shared interface relating equations, Galois representations, local parameters, Hecke spectra, and L-functions. Explain the distinction between a local observation and a globally compatible system, and between almost-all-place matching and full local compatibility.

Primary sources:

- [Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean](../Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean)
- [Results/Clauses/AutomorphicForms/AbstractNumberField/Statement.lean](../Results/Clauses/AutomorphicForms/AbstractNumberField/Statement.lean)
- [Motives/Weights/Statement.lean](../Motives/Weights/Statement.lean)

### 06. Galois representations, Frobenius, and weights

Build fields, prime ideals, inertia, Frobenius conjugacy classes, matrix representations, irreducibility, and semisimplicity. Explain finite-image Artin versus infinite-image geometric representations, purity under every embedding, compatible systems, and arithmetic versus unitary normalization. Frobenius x->x^q acts on extensions of F_q and fixes F_q.

Primary sources:

- [Motives/Weights/Statement.lean](../Motives/Weights/Statement.lean)
- [Motives/SquareRootCancellation/Statement.lean](../Motives/SquareRootCancellation/Statement.lean)
- [Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean](../Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean)

### 07. Automorphic forms, Hecke operators, and Satake parameters

Explain adeles, GL_n, arithmetic quotients, cusp conditions, joint eigenforms, and Satake multisets using the finite Fourier analogy. Cover the conventional AutomorphicForms interfaces and the eigenvalue-1/4 Maass algebraicity result with its actual hypotheses. Distinguish the Laplace eigenvalue from Hecke eigenvalues.

Primary sources:

- [GaussianModel/Ramanujan/Statement.lean](../GaussianModel/Ramanujan/Statement.lean)
- [GaussianModel/AllRanks/Statement.lean](../GaussianModel/AllRanks/Statement.lean)
- [AutomorphicForms/GeneralLinear](../AutomorphicForms/GeneralLinear/)
- [AutomorphicForms/EigenvalueOneQuarter/Statement.lean](../AutomorphicForms/EigenvalueOneQuarter/Statement.lean)

### 08. L-functions, completion, and spectral statistics

Derive local determinant factors, Euler products, bad-place parameters, gamma factors, conductor, duality, and pole removal. Explain unitary critical line 1/2 versus arithmetic weight-w center (w+1)/2. Keep Ramanujan bounds, Selberg bounds, Sato-Tate laws, RH, and square-root cancellation distinct. Explain why the SU(2) law is not uniform angle sampling.

Primary sources:

- [Results/Clauses/LFunctions/GrandRiemannHypothesis/Statement.lean](../Results/Clauses/LFunctions/GrandRiemannHypothesis/Statement.lean)
- [GaussianModel/Corollaries/Statement.lean](../GaussianModel/Corollaries/Statement.lean)
- [Motives/SquareRootCancellation/Statement.lean](../Motives/SquareRootCancellation/Statement.lean)
- [GaussianModel/MaassForms/RamanujanSelbergSatoTate/Statement.lean](../GaussianModel/MaassForms/RamanujanSelbergSatoTate/Statement.lean)

### 09. Gaussian geometry and the RH mechanism

Map the distinctive construction from ranked linear algebra and Gaussian readings through heights, codes, realized sections, covers, geometric crossing bounds, and spectral consequences. Treat this as a conceptual proof map; each arrow needs its own definitions, existence statements, and hypotheses.

Primary sources:

- [GaussianModel/Foundations/Statement/MainTheorems.lean](../GaussianModel/Foundations/Statement/MainTheorems.lean)
- [GaussianModel/Foundations/RiemannHypothesisAndCodes.lean](../GaussianModel/Foundations/RiemannHypothesisAndCodes.lean)
- [GaussianModel/AllRanks/Main.lean](../GaussianModel/AllRanks/Main.lean)
- [GaussianModel/Ramanujan/Main.lean](../GaussianModel/Ramanujan/Main.lean)

### 10. Real-valued rank, flags, and Gaussian readings

Introduce Lin, selected subobjects, exactness, real-valued rank, the rank metric, independent sites, and World. Derive flag probability tails, joint laws, Gaussian covariance, and conditional-entropy stability using finite coordinate and normal-variable examples. Rank distance is not angular distance and rank is not defined as Shannon entropy.

Primary sources:

- [GaussianModel/Foundations/LinearAlgebra/Basic.lean](../GaussianModel/Foundations/LinearAlgebra/Basic.lean)
- [GaussianModel/Foundations/LinearAlgebra/Rank.lean](../GaussianModel/Foundations/LinearAlgebra/Rank.lean)
- [GaussianModel/Foundations/Flag/Defs.lean](../GaussianModel/Foundations/Flag/Defs.lean)
- [GaussianModel/Foundations/Motives/Readings/Defs.lean](../GaussianModel/Foundations/Motives/Readings/Defs.lean)
- [GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean](../GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean)

### 11. Height, slopes, and Riemann-Roch realization

Explain arithmetic height, volume, degree, slope, sheaves, and the H0/H1 variational quantities. Show the weighted-ReLU formulas for the relevant saturated pair, then Theorem A realizing admissible section ranks with its width bounds. Explain conservative extensions, rescaling, and ultralimits as a compatible existence construction.

Primary sources:

- [GaussianModel/Foundations/Sheaves/Slopes/Basic.lean](../GaussianModel/Foundations/Sheaves/Slopes/Basic.lean)
- [GaussianModel/Foundations/Sheaves/Slopes/Steps.lean](../GaussianModel/Foundations/Sheaves/Slopes/Steps.lean)
- [GaussianModel/Foundations/RiemannRoch/Defs.lean](../GaussianModel/Foundations/RiemannRoch/Defs.lean)
- [GaussianModel/Foundations/RiemannRoch/Main.lean](../GaussianModel/Foundations/RiemannRoch/Main.lean)
- [GaussianModel/Foundations/Statement/Curves.lean](../GaussianModel/Foundations/Statement/Curves.lean)

### 12. Theta codes, logarithmic flows, and covers

Explain flow position and compact phase, prime positions log p, theta subspace families, divisors, congruence rules, arithmetic labels, and covers. Separate the actual Gaussian probability construction from the narrower proposition named Gaussian over Q(i). Do not equate these codes automatically with error-correcting codes or theta families with one classical theta series.

Primary sources:

- [GaussianModel/Foundations/Flow/Defs.lean](../GaussianModel/Foundations/Flow/Defs.lean)
- [GaussianModel/Foundations/Defs/Code.lean](../GaussianModel/Foundations/Defs/Code.lean)
- [GaussianModel/Foundations/Statement/Codes.lean](../GaussianModel/Foundations/Statement/Codes.lean)
- [GaussianModel/Foundations/Theta/Main.lean](../GaussianModel/Foundations/Theta/Main.lean)
- [GaussianModel/FormsAsCovers/Statement.lean](../GaussianModel/FormsAsCovers/Statement.lean)

### 13. Crossing bounds, Weil inequalities, and classical RH

Trace Theorem B for faithful Lipschitz codes on commutative Lie flows with independent prime classes. Explain profile kernels, localized balanced bumps, the Bezout height budget, periodic crossings, prime inequalities, and Mellin/Laplace residue exclusion. Separate the planar-crossing seed from arithmetic orbit crossings, and give the final ordinary RiemannHypothesis wrapper.

Primary sources:

- [GaussianModel/Foundations/Statement/Curves.lean](../GaussianModel/Foundations/Statement/Curves.lean)
- [GaussianModel/Foundations/Orbits/Bezout.lean](../GaussianModel/Foundations/Orbits/Bezout.lean)
- [GaussianModel/Foundations/Orbits/Theorems.lean](../GaussianModel/Foundations/Orbits/Theorems.lean)
- [GaussianModel/Foundations/Hecke/WeilInequality.lean](../GaussianModel/Foundations/Hecke/WeilInequality.lean)
- [GaussianModel/Foundations/RiemannHypothesisAndCodes.lean](../GaussianModel/Foundations/RiemannHypothesisAndCodes.lean)

### 14. Shtukas, Hodge signs, and all-rank bounds

Explain the repository-specific shtuka profile and tensor-lattice definitions, how their existence enters all-rank RH, and how forbidden zeros yield incompatible intersection classes. Trace the separate Gram/intersection sign route to Ramanujan. Keep positivity intuition distinct from the required realization theorem and preserve rank and local hypotheses.

Primary sources:

- [Results/Clauses/Defs/Shtuka.lean](../Results/Clauses/Defs/Shtuka.lean)
- [GaussianModel/AllRanks/Main.lean](../GaussianModel/AllRanks/Main.lean)
- [GaussianModel/AllRanks/HodgeSign/NoPairOfClasses.lean](../GaussianModel/AllRanks/HodgeSign/NoPairOfClasses.lean)
- [GaussianModel/Ramanujan/GramIntersectionMatrix/Main.lean](../GaussianModel/Ramanujan/GramIntersectionMatrix/Main.lean)
- [GaussianModel/Ramanujan/Main.lean](../GaussianModel/Ramanujan/Main.lean)

### 15. Reciprocity and functoriality

Explain how arithmetic and automorphic data are constructed, matched, transferred, and descended. Connect the finite-image Artin, regular/all-weight reciprocity, local Langlands, Fontaine-Mazur, and functoriality branches, without erasing their different input hypotheses.

Primary sources:

- [ArtinConjecture/AllFieldsProofs](../ArtinConjecture/AllFieldsProofs/)
- [Reciprocity/AllWeights](../Reciprocity/AllWeights/)
- [Reciprocity/LocalLanglands](../Reciprocity/LocalLanglands/)
- [Functoriality/AllFields/Statement.lean](../Functoriality/AllFields/Statement.lean)
- [Results/Main.lean](../Results/Main.lean)

### 16. Artin representations, deformation, and patching

Cover Strong Artin and Artin/Dedekind analytic conclusions, including trivial-constituent poles. Explain ordinary regular potential automorphy, soluble layers, deformation and Hecke rings, coherent level complexes, Artinian quotients, and automorphic support. Use a consistency/inverse-limit analogy while identifying the actual proof interfaces.

Primary sources:

- [ArtinConjecture/GaloisFields/Statements/MainTheorems/StrongArtinDedekind.lean](../ArtinConjecture/GaloisFields/Statements/MainTheorems/StrongArtinDedekind.lean)
- [ArtinConjecture/GaloisFields/Families/Patching/FamilyRing.lean](../ArtinConjecture/GaloisFields/Families/Patching/FamilyRing.lean)
- [ArtinConjecture/GaloisFields/Families/Patching/ComplexesExistence.lean](../ArtinConjecture/GaloisFields/Families/Patching/ComplexesExistence.lean)
- [ArtinConjecture/AllFields/Assembly/Support/Main.lean](../ArtinConjecture/AllFields/Assembly/Support/Main.lean)
- [ArtinConjecture/SolubleLayers](../ArtinConjecture/SolubleLayers/)

### 17. Local-global reciprocity and p-adic comparison

Explain local Langlands and Weil-Deligne data at bad places, regular/all-weight correspondence, period rings, Hodge-Tate/de Rham/crystalline/semistable conditions, Fontaine-Mazur automorphy, and weight-monodromy. State the precise arithmetic hypotheses of ArithmeticRepresentationsAreDeRham; do not broaden it to all continuous representations. Trace intermediate conditions to final assemblies.

Primary sources:

- [Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean](../Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean)
- [Reciprocity/FontaineMazur/Automorphy/NumberFields/Statement.lean](../Reciprocity/FontaineMazur/Automorphy/NumberFields/Statement.lean)
- [Reciprocity/LocalLanglands](../Reciprocity/LocalLanglands/)
- [PadicHodgeTheory/PeriodRings/Defs.lean](../PadicHodgeTheory/PeriodRings/Defs.lean)
- [PadicHodgeTheory/DeRham/Global/Statement.lean](../PadicHodgeTheory/DeRham/Global/Statement.lean)

### 18. Functoriality, Langlands groups, and Arthur parameters

Explain the common group/representation picture, forms as covers, direct and isobaric sums, tensor and symmetric powers, duals, base change, and induction. Compute the rank-two tensor-square example and explain its reducibility. Distinguish almost-all-place transfer from full compatibility. State the split-reductive Arthur extension within its scope.

Primary sources:

- [GaussianModel/Corollaries/RepresentationTheorems.lean](../GaussianModel/Corollaries/RepresentationTheorems.lean)
- [GaussianModel/LanglandsGroup](../GaussianModel/LanglandsGroup/)
- [Functoriality/AllFields/Statement.lean](../Functoriality/AllFields/Statement.lean)
- [Functoriality/TensorProducts/Assembly/Main.lean](../Functoriality/TensorProducts/Assembly/Main.lean)
- [Results/Beyond.lean](../Results/Beyond.lean)

### 19. Geometry and reconstruction

Explain the reverse direction from arithmetic spectral and covering data to geometric realization, and the geometric infrastructure supporting it. Compare recognition of abelian varieties, curves/points, and algebraic differential equations; identify what information each reconstruction requires.

Primary sources:

- [Motives/Shtukas/AbelianVarieties/Statement/Main.lean](../Motives/Shtukas/AbelianVarieties/Statement/Main.lean)
- [AnabelianGeometry/ReciprocityLaw/Statement.lean](../AnabelianGeometry/ReciprocityLaw/Statement.lean)
- [PCurvature/Statement.lean](../PCurvature/Statement.lean)
- [AlgebraicGeometry/Resolution/Statement.lean](../AlgebraicGeometry/Resolution/Statement.lean)

### 20. Motives, compatible systems, and abelian-variety reconstruction

Introduce motives through their realizations, weights, compatible systems, Tate modules, and period comparison. Explain the reconstruction Theorem B, its finite-image summand and positive direct-sum multiple, quaternionic/rank-two realizations, and the final internally supplied classical-results closure. Distinguish this Theorem B from the foundation crossing theorem.

Primary sources:

- [Motives/Weights/Statement.lean](../Motives/Weights/Statement.lean)
- [Motives/Shtukas/Statement/RankTwoEllipticCurves.lean](../Motives/Shtukas/Statement/RankTwoEllipticCurves.lean)
- [Motives/Shtukas/AbelianVarieties/Statement/Main.lean](../Motives/Shtukas/AbelianVarieties/Statement/Main.lean)
- [Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Main.lean](../Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Main.lean)
- [Results/AllFields/TensorMotives/Main.lean](../Results/AllFields/TensorMotives/Main.lean)

### 21. Anabelian geometry, sections, and covering towers

Explain finite etale covers, the arithmetic fundamental-group exact sequence for geometrically connected curves, noncommutative versus abelian information, and rational points as sections. Cover genus/properness/base-field conditions, pro-p reconstruction, curve recognition from automorphic/Weil layers, cusps, and towers. Explain the specialized spectral meaning of points are zeros.

Primary sources:

- [AnabelianGeometry/SectionConjecture/Statement/Schemes.lean](../AnabelianGeometry/SectionConjecture/Statement/Schemes.lean)
- [AnabelianGeometry/ProPGrothendieckConjecture/Statement.lean](../AnabelianGeometry/ProPGrothendieckConjecture/Statement.lean)
- [AnabelianGeometry/ReciprocityLaw/Statement.lean](../AnabelianGeometry/ReciprocityLaw/Statement.lean)
- [AnabelianGeometry/CoveringTowers/Main.lean](../AnabelianGeometry/CoveringTowers/Main.lean)
- [GaussianModel/RationalPoints/Statement/Theorems.lean](../GaussianModel/RationalPoints/Statement/Theorems.lean)

### 22. p-curvature, monodromy, and algebraic differential equations

Build the polynomial-matrix H recurrence and contrast sqrt(x) with exp(x) at odd primes. Distinguish the solution-matrix and connection sign conventions, then state the all-sufficiently-large-primes hypothesis, algebraicity/finite-etale-trivialization conclusion, and Katz Lie-algebra statement. Explain the proof role of hulls, jets, zero estimates, and monodromy.

Primary sources:

- [PCurvature/Statement/Curvature.lean](../PCurvature/Statement/Curvature.lean)
- [PCurvature/Statement.lean](../PCurvature/Statement.lean)
- [PCurvature/Main.lean](../PCurvature/Main.lean)
- [PCurvature/GrothendieckKatz/Statement.lean](../PCurvature/GrothendieckKatz/Statement.lean)
- [gln-for-dummies/examples.py](examples.py)

### 23. Blowups, flattening, and characteristic-zero resolution

Explain why singularities, families, base change, and compactification require infrastructure. Work through the cusp y^2=x^3 and chart y=ux, then distinguish that local illustration from the full functorial resolution rule with controlled centers, normal crossings, and characteristic-zero scope. Cover the CurvesAndAbelianSchemes and ForMathlib support layers.

Primary sources:

- [AlgebraicGeometry/Resolution/Statement.lean](../AlgebraicGeometry/Resolution/Statement.lean)
- [AlgebraicGeometry/Resolution/MainTheorem.lean](../AlgebraicGeometry/Resolution/MainTheorem.lean)
- [AlgebraicGeometry/Flattening/Main.lean](../AlgebraicGeometry/Flattening/Main.lean)
- [AlgebraicGeometry/CurvesAndAbelianSchemes](../AlgebraicGeometry/CurvesAndAbelianSchemes/)
- [ForMathlib](../ForMathlib/)

### 24. Heights, finiteness, and special loci

Connect arithmetic information size, geometric complexity, bounded parameter data, finiteness, and effective search. Introduce heights, discriminants, periods, isogenies, special loci, and the distinction between existence, computability, explicit bounds, and computational feasibility.

Primary sources:

- [AbcConjecture/NumberFields/Foundations/Statement.lean](../AbcConjecture/NumberFields/Foundations/Statement.lean)
- [AbelianVarieties/UniformBounds/Statement.lean](../AbelianVarieties/UniformBounds/Statement.lean)
- [ZilberPink/Siegel/Statement.lean](../ZilberPink/Siegel/Statement.lean)
- [gln-for-dummies/understanding_gln.md](understanding_gln.md)

### 25. abc, radicals, and effective height bounds

Explain height as arithmetic bit length, radicals as distinct-prime support, the 1+8=9 example, the epsilon-dependent constant, number-field/discriminant refinements, and effective statements. Map the proof pipeline through integral coordinates, controlled polynomial certificates, local vanishing, and degree/height budgets. Preserve conditional interfaces and later supplied inputs.

Primary sources:

- [AbcConjecture/NumberFields/Foundations/Statement.lean](../AbcConjecture/NumberFields/Foundations/Statement.lean)
- [AbcConjecture/NumberFields/Main.lean](../AbcConjecture/NumberFields/Main.lean)
- [AbcConjecture/NumberFields/Effective/Main.lean](../AbcConjecture/NumberFields/Effective/Main.lean)
- [AbcConjecture/SerreUniformity](../AbcConjecture/SerreUniformity/)

### 26. Periods, isogenies, and Mumford-Tate structures

Explain complex tori and period lattices, polarizations, isogenies, endomorphisms, Hodge and Tate tensors, theta models, and uniform abelian-variety bounds. Relate p-adic period/rank-negligible error methods to arithmetic recognition. Use the Ackermann-sized bound to distinguish effectiveness from practical enumeration.

Primary sources:

- [AbelianVarieties/UniformBounds/Basic.lean](../AbelianVarieties/UniformBounds/Basic.lean)
- [AbelianVarieties/UniformBounds/Statement.lean](../AbelianVarieties/UniformBounds/Statement.lean)
- [AbelianVarieties/UniformBounds/Main.lean](../AbelianVarieties/UniformBounds/Main.lean)
- [AbelianVarieties/MumfordTate/ThetaModels/MumfordTateStatement.lean](../AbelianVarieties/MumfordTate/ThetaModels/MumfordTateStatement.lean)
- [AbelianVarieties/PadicPeriodBound](../AbelianVarieties/PadicPeriodBound/)

### 27. Zilber-Pink and unlikely intersections

Develop expected intersection dimension, special loci, defect, optimal subvarieties, and atypicality. Work through roots of unity on x+y=1, then cover tori, elliptic/modular, Siegel/Shimura, and effective variants with their distinct hypotheses. Explain the bridge from too many constrained points to hidden special geometry and bounded classifications.

Primary sources:

- [ZilberPink/Tori/Statement.lean](../ZilberPink/Tori/Statement.lean)
- [ZilberPink/EllipticPowers/Statement.lean](../ZilberPink/EllipticPowers/Statement.lean)
- [ZilberPink/Siegel/Statement.lean](../ZilberPink/Siegel/Statement.lean)
- [ZilberPink/Siegel/Assembly/Main.lean](../ZilberPink/Siegel/Assembly/Main.lean)
- [ZilberPink/SiegelEffective/Statement.lean](../ZilberPink/SiegelEffective/Statement.lean)
- [ZilberPink/Shimura/Statement.lean](../ZilberPink/Shimura/Statement.lean)

### 28. Results, implications, and further reading

Summarize the final public theorem bundles, how they differ from the distinctive intermediate constructions, and what follows if the theory is correct. Distinguish established repository conclusions from deductions and computational possibilities. Provide a branch-aware reading route, supported applications, and exact limitations on algorithmic claims.

Primary sources:

- [Results/Main.lean](../Results/Main.lean)
- [Results/Definitions.lean](../Results/Definitions.lean)
- [Results/Beyond.lean](../Results/Beyond.lean)
- [gln-for-dummies/source_map.md](source_map.md)
- [gln-for-dummies/detailed_notes.md](detailed_notes.md)

## Source and explanation rules

1. Read a proposition's actual definition before paraphrasing its theorem. Link a result to its supplying theorem/assembly, not just a `def` bearing an impressive name.
2. Start with `Challenge.lean`, `comparator.json`, and the `Results` front doors, then trace selected constructions downward. `Challenge` is the compact specification; it is not a substitute for the solution tree's proof bodies.
3. Distinguish all-but-finitely-many places, density-one places, and every sufficiently large prime. Keep continuity, irreducibility, geometric/Hodge conditions, and base-field restrictions visible.
4. Track weights, twists, residue sizes, Frobenius inverses, bad factors, and critical-line shifts. Never compare arithmetic eigenvalues of size square-root q with unitary eigenvalues without naming the normalization.
5. Distinguish the information/geometry layer from conventional number fields, adeles, schemes, representations, and analytic functions used by the final results.
6. A small computation can explain a definition or verify a finite identity. It does not supply an infinite compatibility condition, a global analytic continuation, or a proof of equidistribution.
7. Treat existence, explicit bounds, computability, and practical algorithms as separate outcomes. State the positive-multiple and finite-image qualifications in reconstruction results.
8. Prefer repository-relative source citations. Older learning notes may contain local machine paths; use the path suffix after `gln/` to find the corresponding repository file.

## Coverage of every mathematical branch

| Branch | Main pages |
|---|---|
| `AbcConjecture` | abc, radicals, and effective height bounds |
| `AbelianVarieties` | Periods, isogenies, and Mumford-Tate structures |
| `AlgebraicGeometry` | Blowups, flattening, and characteristic-zero resolution |
| `AnabelianGeometry` | Anabelian geometry, sections, and covering towers |
| `ArtinConjecture` | Artin representations, deformation, and patching |
| `AutomorphicForms` | Automorphic forms, Hecke operators, and Satake parameters |
| `ForMathlib` | Reading Lean definitions and proof assemblies; geometric infrastructure |
| `Functoriality` | Functoriality, Langlands groups, and Arthur parameters |
| `GaussianModel` | Gaussian geometry and the RH mechanism, its five detailed pages, and functoriality |
| `Motives` | Galois representations/weights and abelian-variety reconstruction |
| `PCurvature` | p-curvature, monodromy, and algebraic differential equations |
| `PadicHodgeTheory` | Local-global reciprocity and p-adic comparison |
| `Reciprocity` | Arithmetic/spectral dictionary and local-global reciprocity |
| `Results` | Overview, Lean assemblies, and results/implications |
| `ZilberPink` | Zilber-Pink and unlikely intersections |

## Concrete first lesson

Use the fixed curve y² = x³ − x + 1 at p = 5. Its point count is 8, so a₅ = −2; the Frobenius polynomial is X² + 2X + 5; its roots are −1 ± 2i; dividing by square-root 5 puts them on the unit circle. Then derive the local factor, extend via the trace recurrence, and tensor the eigenvalues. This sequence supplies a concrete interface for the advanced theory to attach to.

## Publishing handoff

The local repository's origin is `yepher/gln` (`git@github.com:yepher/gln.git` over SSH), on branch `main`. This map and configuration are local preparation. Include `.devin/wiki.json` and the `gln-for-dummies` learning material in the GitHub repository you want indexed, then generate or refresh its wiki through DeepWiki/Devin. [DeepWiki generation instructions](https://docs.devin.ai/work-with-devin/deepwiki#getting-started).

If publishing through a fork, push to that fork and index its GitHub URL. Check that the generated sidebar includes all configured pages and that citations resolve to the indexed repository. Local absolute paths in older guide files are not web citations.
