# Detailed mathematical notes and source appendices

For unfamiliar words, use the [plain-language terminology guide](terminology.md), including the distinction between [associated spectra](terminology.md#associated-spectra) and [L-functions](terminology.md#l-function).

The [video companion library](media/video_library.md) supplies conventional prerequisites for these appendices: linear algebra, probability, Galois theory, Riemann–Roch, p-adic comparison, covering spaces, and the specialist branches. Levels and scope are labeled beside each lecture.

These appendices expand the [main learning guide](understanding_gln.md). They retain precise definitions, hypotheses, proof strategies, numerical examples, and source anchors across the repository's principal mathematical branches. The mathematics is taken as accurate for this exploration. Explanatory analogies, proof-strategy syntheses, and deductions are identified as such; small Python calculations are teaching examples created for the guide.

All displayed source paths are relative to the repository root, `/Users/chriswilson/yephworking/github/gln`. Their links open the corresponding original file, and a trailing line number or range identifies the source anchor. Every original repository file was left unchanged. The exploration maps the full source tree and closely reads selected definitions, statements, proof spines, and final assemblies; it does not claim an individual reading or separate validation of every proof line.

Use Appendix A for the Gaussian/rank/geometry machinery and spectral results; Appendix B for reciprocity, arithmetic representations, motives, and p-adic Hodge theory; Appendix C for anabelian geometry, heights, differential equations, and finiteness; and Appendix D for final hypothesis closure, the exact arithmetic de Rham assumptions, and a ten-file reading route.

## A. Gaussian geometry, automorphic forms, and functoriality

### The organizing construction

**Interpretation:** This part of the repository tries to turn prime-indexed spectral data into actual geometry. It creates a continuous, probabilistic linear algebra in which rank behaves like normalized dimension and probability, constructs arithmetic objects from it, and uses intersection signs/positivity to force sharp spectral bounds and critical-line zeros. It then identifies automorphic forms with representations of a common group, making tensor operations into automorphic transfers.

It is not a replacement for logic or ordinary arithmetic. The final theorem types use ordinary number fields, adeles, matrices, continuous homomorphisms, complex analytic functions and Mathlib's `RiemannHypothesis`. The unconventional layer is a new intermediate geometric/model construction.

### 1. Start with finite linear algebra, then normalized rank

[GaussianModel/Foundations/LinearAlgebra/Basic.lean:68](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/LinearAlgebra/Basic.lean:68) defines `Lin` as an additive abelian group M with selected subgroups of finite powers M^I, closed under intersections and integer-matrix images/preimages. `Lin.Sub` starts at :79. It deliberately requires less initially than a vector space over a fixed conventional field.

[GaussianModel/Foundations/LinearAlgebra/Rank.lean:8](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/LinearAlgebra/Rank.lean:8) adds a real rank function with rank(top in one coordinate)=1, strict monotonicity, and exactness:

rk(X intersect ker f) + rk(f(X)) = rk(X).

Consequences in the file include product additivity and rk(top in I coordinates)=|I|. [GaussianModel/Foundations/LinearAlgebra/Lattice.lean:6](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/LinearAlgebra/Lattice.lean:6) has modular dimension identity rk(A join B)+rk(A meet B)=rk(A)+rk(B). At :23 it defines excess exc(A,B)=rk(A join B)-rk(B), and :63–74 builds the metric

d(A,B)=exc(A,B)+exc(B,A)=rk(A join B)-rk(A meet B).

**Toy model / interpretation:** In C^N, take rk(V)=dim(V)/N. If N=100, A and B are coordinate subspaces of dimension 60 and share 55 coordinates, then rk(A)=rk(B)=0.60, rk(A meet B)=0.55, rk(A join B)=0.65, d=0.10. This is disagreement in dimension, analogous to Hamming/symmetric-difference size. It is not angle between subspaces. Rotating a 1D line by a tiny nonzero angle still produces a large rank distance in a fixed finite dimension. Limits across increasing sizes are essential to get genuinely continuous real ranks.

[GaussianModel/Foundations/LinearAlgebra/Rank.lean:112](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/LinearAlgebra/Rank.lean:112) requires completeness of these metric subspace spaces. [GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean:14](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean:14) adds sites, with every object supported on countably many sites. :30 says tensor ranks multiply for objects on disjoint site sets. :46 adds divisors, height ht, and volume vol; degree is vol-height (:75–76). :97 defines `World`, combining tensor structure, completeness, degrees and invariance, plus packing and tensor slope laws.

**Engineering analogy:** A typed intermediate representation with a cost/size semantics. Rank is observable information size; height is arithmetic complexity; sites give independent resource partitions; maps preserve enough structure that constructions can be composed and limits taken. This is an analogy, not a definition of rank as Shannon entropy.

### 2. From probability tails to subspace flags

[GaussianModel/Foundations/Flag/Defs.lean:9–22](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Flag/Defs.lean:9) defines decreasing threshold families Y(t) with a measure law satisfying

P(X >= t)=rk(Y(t))

when total rank is 1. At :56–67 joint laws are tied to intersection ranks, giving covariance/pairing and an L2-style distance. Thus probability distributions are encoded by nested subspaces, instead of only by random variables on a conventional sample space.

[GaussianModel/Foundations/Motives/Readings/Defs.lean:44–51](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Motives/Readings/Defs.lean:44) supplies ordinary uniform product measure and conditional entropy of finitary observations. :55–61 defines Charts with finite reversible gates and flags q(c) such that

law(q(c)) = N(0, sum_i c_i^2),
<pair q(c), q(c')> = sum_i c_i c'_i.

:70–74 supplies an entropic stability bound:

d2(flag(k),flag(k')) <= sqrt(H(k|k')) + sqrt(H(k'|k)).

Gaussian here really means the normal distribution, not merely Gaussian integers. [GaussianModel/Foundations/Motives/Readings/Splitting/GaussianFlags.lean:97](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Motives/Readings/Splitting/GaussianFlags.lean:97) proves the Gaussian law of q(c). The library also has actual central-limit arguments in [GaussianModel/Foundations/Motives/Readings/Values/CentralLimit.lean:149](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Motives/Readings/Values/CentralLimit.lean:149).

[GaussianModel/Foundations/ChargedBits/Defs.lean:10](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/ChargedBits/Defs.lean:10) defines a reversible gate with a read/write footprint; :14 defines charges, including covariance equal to dot product and bounded fourth moment, site support, and gate equivariance. :36 supplies existence claims; [GaussianModel/Foundations/ChargedBits/Main.lean](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/ChargedBits/Main.lean) derives the charged-bit model instance from an initial model.

**Python toy, illustrative rather than execution of a Lean construction:**

```python
import numpy as np
rng = np.random.default_rng(7)
x = rng.normal(size=(200_000, 2))
a = x @ np.array([1., 2.])
b = x @ np.array([2., -1.])
print(a.var(), b.var(), np.cov(a, b)[0, 1])
# approximately 5, 5, 0
print((a >= 0).mean())
# approximately 0.5; interpreted as rank of the t=0 threshold
```

This illustrates covariance/threshold semantics. The actual theory needs exact lattice, arithmetic height, and compatibility structures absent from this simulation.

A particularly concrete finite-observation bridge appears in [Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean:14–22](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean:14) and :58–83: partitions/observations determine entropy, independent normal coordinates, and rank=Gaussian probability. It gives a second, directly finite-information entry into the same Gaussian geometry.

### 3. Encode arithmetic by a real flow and prime shifts

[GaussianModel/Foundations/Flow/Defs.lean:7–24](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Flow/Defs.lean:7) defines a group Z equipped with an additive position map pos:Z→R, compact kernel, a central copy of R, and compatible proper metric. A helpful picture is **real logarithmic scale plus compact phase/symmetry**. Multiplication adds position.

[GaussianModel/Foundations/Defs/Code.lean:9](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Defs/Code.lean:9) defines prime classes cls(p) with positive, diverging positions and equidistribution. Arithmetic specializations use pos(cls(p))=log p; powers correspond to repeated prime/Frobenius motion.

[GaussianModel/Foundations/Statement/Codes.lean:33–42](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Statement/Codes.lean:33) defines an arithmetic theta family A(t) of subspaces, uniform continuity, height growth <=C exp(t), and a controlled congruence relating A(t+j log p) to A(t) at the divisor of p. It is nonconstant. This turns multiplication by p into translation by log p, while remembering its arithmetic place through a divisor. :50–52 defines a Cover: an extension with a faithful compact phase group and a fixed-field condition. :14–22 defines the corresponding action on the generalized field.

**Interpretation:** Think of a data representation in which rescaling by p acts like a time shift, while each p has its own local consistency constraint. A cover holds extra symmetry information that cannot be read from the base theta sequence alone. The final representation extracts a small matrix from this large symmetry object.

Theta here is formally the subspace family above. Classical theta sums and Poisson patterns are useful motivation, but do not replace this definition.

### 4. How the repository gets RH from geometry

[GaussianModel/Foundations/Defs/Code.lean:41–48](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Defs/Code.lean:41) defines a Weil inequality for prime sums, with main term proportional to exp(t) and error C sqrt(exp(t)). `CodesGiveWeil` turns a faithful Lipschitz code plus commutative Lie flow/independence into that inequality.

[GaussianModel/Foundations/RiemannHypothesisAndCodes.lean:9](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/RiemannHypothesisAndCodes.lean:9) concludes Mathlib's ordinary RiemannHypothesis from `Join.weilBound Q`; :11–17 extend to Hecke/idelic settings and prime sums. :35–38 constructs enough codes for every unitary idele-class character. This is a substantive bridge, not a numerical observation about zeros.

At all ranks, [GaussianModel/AllRanks/Statement.lean:10–18](/Users/chriswilson/yephworking/github/gln/GaussianModel/AllRanks/Statement.lean:10) defines eigenforms over a number field with ordinary adelic cusp function and Satake parameters. :22–32 states the RH/rank-one outputs. :44–48 has a critical-line formulation using Godement–Jacquet-type integrals against test functions.

[GaussianModel/AllRanks/Main.lean:7–9](/Users/chriswilson/yephworking/github/gln/GaussianModel/AllRanks/Main.lean:7) derives RH and critical-line statements from existence of Shtukas. [GaussianModel/AllRanks/ModeratePlaces/Main.lean:12–20](/Users/chriswilson/yephworking/github/gln/GaussianModel/AllRanks/ModeratePlaces/Main.lean:12) constructs Shtukas from an arithmetic ambient model, far chains, a large setting, a leg, values and a sign condition. [GaussianModel/AllRanks/HodgeSign/Main.lean:10–20](/Users/chriswilson/yephworking/github/gln/GaussianModel/AllRanks/HodgeSign/Main.lean:10) makes the bridge from these objects to absence of the formal type `Zeta.Zero`. [GaussianModel/AllRanks/HodgeSign/NoPairOfClasses.lean:11–36](/Users/chriswilson/yephworking/github/gln/GaussianModel/AllRanks/HodgeSign/NoPairOfClasses.lean:11) explains the contradiction architecture: an offending zero supplies a pair of classes; Hodge/intersection orthogonality and sign constraints show no such pair exists.

**Interpretive proof skeleton:**

Arithmetic spectral data → generalized geometric space → classes associated to a hypothetical off-line zero → incompatible intersection/sign relations → zero excluded.

This is reminiscent of the way finite-field RH is tied to Frobenius acting on cohomology and polarization/weights. It is a comparison of architecture, not a claim that the objects are literally the classical finite-field construction.

### 5. Automorphic forms are structured signals

[GaussianModel/Ramanujan/Statement.lean:26–40](/Users/chriswilson/yephworking/github/gln/GaussianModel/Ramanujan/Statement.lean:26) defines cusp forms as nonzero continuous bounded functions on GL_n(A_E), invariant on the left under GL_n(E), with vanishing unipotent averages. :69–72 defines Satake parameters through a family of Hecke eigenrelations. These are ordinary matrix groups over adeles, not generalized Lin objects.

**Engineering analogy:** A signal on a quotient space with symmetry, with Hecke operators playing the role of a commuting family of filters. An eigenform is a common eigen-signal; its prime-indexed spectral fingerprint consists of the eigenvalues alpha_{v,i}. The multiset, or characteristic polynomial, matters, not the ordering of eigenvalues.

At an unramified place v, q_v=|O_E/v| and the local L-factor is

L_v(s) = product_i (1-alpha_{v,i} q_v^{-s})^{-1} = det(I-q_v^{-s} A_v)^{-1}.

[GaussianModel/AllRanks/Statement.lean:20](/Users/chriswilson/yephworking/github/gln/GaussianModel/AllRanks/Statement.lean:20) gives the factor. The global L-function glues the prime factors via a convergent Euler product initially on Re(s)>1; continuation and critical-line zeros are additional assertions, not automatic features of taking the product.

### 6. Ramanujan, Selberg, Sato–Tate: three different constraints

- **Ramanujan:** normalized unramified Satake eigenvalues have |alpha_i|=1. Exact all-rank statement: [GaussianModel/Ramanujan/Statement.lean:80](/Users/chriswilson/yephworking/github/gln/GaussianModel/Ramanujan/Statement.lean:80); theorem [GaussianModel/Ramanujan/Main.lean:11](/Users/chriswilson/yephworking/github/gln/GaussianModel/Ramanujan/Main.lean:11). GL2 gives alpha=e^{i theta}, beta=e^{-i theta} (for determinant one), so a_p=alpha+beta=2 cos(theta) in [-2,2]. Cusp forms can have other central characters; do not silently assume every determinant is 1.
- **Selberg:** the relevant Laplace eigenvalue is >=1/4. [GaussianModel/MaassForms/RamanujanSelbergSatoTate/Statement.lean:24](/Users/chriswilson/yephworking/github/gln/GaussianModel/MaassForms/RamanujanSelbergSatoTate/Statement.lean:24) states this for Steinberg-at-a-prime Maass forms. Its hypothesis is a newform whose level has some prime with exponent exactly 1. The broader Functoriality GL2 clauses include real/complex Selberg statements; do not widen the smaller Maass lemma's scope casually.
- **Sato–Tate:** distribution of the prime fingerprints follows Haar measure on a compact group. [GaussianModel/Corollaries/Statement.lean:42–47](/Users/chriswilson/yephworking/github/gln/GaussianModel/Corollaries/Statement.lean:42) gives the general compact-group law and sharp moments. Normalization is required (:57). The GL2 Steinberg statement has semicircle density sqrt(4-t²)/(2*pi) on [-2,2], at [GaussianModel/MaassForms/RamanujanSelbergSatoTate/Statement.lean:36–39](/Users/chriswilson/yephworking/github/gln/GaussianModel/MaassForms/RamanujanSelbergSatoTate/Statement.lean:36). General forms need not all have this same group or same semicircle law.

Ramanujan bounds each event, Sato–Tate describes distribution across events, and RH controls cancellation/error in weighted sums. These are three distinct mathematical questions.

**Numerical toy:** theta=pi/3 gives alpha=1/2+i sqrt(3)/2, beta=conj(alpha), trace=1, determinant=1. At p=5 and s=2 the local factor is 1/(1-1/25+1/625)=625/601≈1.0399334. The symmetric square has eigenvalues alpha²,1,beta², trace=0, while the tensor square has alpha²,1,1,beta², trace=1. This distinguishes symmetric power from ordinary tensor power.

**Ramanujan proof spine visible in code:** [GaussianModel/Ramanujan/GramIntersectionMatrix/Main.lean](/Users/chriswilson/yephworking/github/gln/GaussianModel/Ramanujan/GramIntersectionMatrix/Main.lean) builds a Gram/intersection matrix from cycles; `degreeAt_cycle` identifies an intersection number with a matrix entry; `hasSign` derives the Hodge sign; `tempered` turns it into |alpha_i|=1. [GaussianModel/Ramanujan/Automorphic/EveryRank.lean](/Users/chriswilson/yephworking/github/gln/GaussianModel/Ramanujan/Automorphic/EveryRank.lean) combines rank-two with the higher-rank local law. [GaussianModel/Ramanujan/BaseChange/Main.lean](/Users/chriswilson/yephworking/github/gln/GaussianModel/Ramanujan/BaseChange/Main.lean) uses spectral/Kuznetsov comparison and induction on rank to reach all places. These files expose the conceptual proof spine; the detailed local geometry occupies many further modules.

### 7. Forms as covers and the common Langlands group

[GaussianModel/FormsAsCovers/Statement.lean:14–18](/Users/chriswilson/yephworking/github/gln/GaussianModel/FormsAsCovers/Statement.lean:14) defines IsCover(f): for an absolute cover N and arithmetic labels for E, a continuous irreducible unitary representation rho of the label group exists and matches the Satake eigenvalue multisets at all but finitely many places.

This is not merely an equality of numerical L-functions. It identifies the eigenvalue fingerprint with characteristic roots of rho(Frob_v). Unitary representation immediately explains the modulus-one condition. Irreducibility corresponds to cuspidality.

There is also an overloaded name: [GaussianModel/FormsAsCovers/Statement.lean:20](/Users/chriswilson/yephworking/github/gln/GaussianModel/FormsAsCovers/Statement.lean:20) defines `Gaussian` as the assertion first over a field with IsCyclotomicExtension {4} Q k, i.e. the Gaussian field Q(i). It does **not** mean every general statement is restricted to Q(i): the repo supplies descent/transfer and broader final clauses. [GaussianModel/FormsAsCovers/MainTheorem/MainTheorem/Main.lean:16](/Users/chriswilson/yephworking/github/gln/GaussianModel/FormsAsCovers/MainTheorem/MainTheorem/Main.lean:16) establishes `Gaussian ∧ Rational` from KnownAtInfinity and geometry of allowed eigenforms; [GaussianModel/FormsAsCovers/Correspondence/Main.lean:97](/Users/chriswilson/yephworking/github/gln/GaussianModel/FormsAsCovers/Correspondence/Main.lean:97) assembles cover correspondence from high-rank geometry, with ranks 1 and 2 handled separately.

[GaussianModel/Corollaries/Claims.lean:37](/Users/chriswilson/yephworking/github/gln/GaussianModel/Corollaries/Claims.lean:37) makes a bijection between cusp forms modulo agreement of almost-all local parameters and irreducible unitary representations modulo conjugacy. :74–89 specifies transfer, RH/functional equation, and equidistribution. [GaussianModel/Corollaries/Corollaries.lean:15](/Users/chriswilson/yephworking/github/gln/GaussianModel/Corollaries/Corollaries.lean:15) bundles the consequences from four explicit ingredients: Ramanujan, Forward E, Converse E, Equations E.

**Engineering analogy:** An intermediate representation/compiler architecture. Arithmetic/Galois data and automorphic eigenforms are two front ends. The common representation object is the shared IR, and matching Frobenius/Satake characteristic polynomials is the interoperability contract. This analogy is interpretation, not a proof.

### 8. Tensor functoriality and operations on eigenvalues

For A with eigenvalues alpha_i and B with beta_j, A⊗B has all products alpha_i beta_j. Dimension multiplies; trace multiplies; direct-sum dimensions and traces add. Sym^m in rank two has alpha^j beta^(m-j), 0<=j<=m. Base change at residue degree f sends eigenvalues to alpha_i^f.

For A=diag(exp(i*pi/3), exp(-i*pi/3)) and B=diag(i,-i), tensor eigenvalues are exp(i*5pi/6),exp(-i*pi/6),exp(i*pi/6),exp(-i*5pi/6), sum 0; each has modulus 1.

[GaussianModel/Corollaries/Statement.lean:59](/Users/chriswilson/yephworking/github/gln/GaussianModel/Corollaries/Statement.lean:59) formalizes weak functoriality for any continuous group homomorphism r from a product of GL groups to GL_N: the transformed local fingerprints come from a multiset of cusp forms, with total rank N, at almost all places. This can decompose; the claim is not always a single cusp form.

[GaussianModel/Corollaries/Claims.lean:74–75](/Users/chriswilson/yephworking/github/gln/GaussianModel/Corollaries/Claims.lean:74) and [GaussianModel/Corollaries/RepresentationTheorems.lean:87–93](/Users/chriswilson/yephworking/github/gln/GaussianModel/Corollaries/RepresentationTheorems.lean:87) give the single-cusp criterion: the output multiset has cardinality 1 iff the composite representation is irreducible. :95–106 transfers analytic properties and identifies the pole order at s=1 as minus the dimension of fixed vectors. :108–114 obtains equidistribution after real-scale normalization.

[GaussianModel/TensorProducts/Statement.lean](/Users/chriswilson/yephworking/github/gln/GaussianModel/TensorProducts/Statement.lean) independently specifies tensor-product RH, prime sums with error x^(1/2+epsilon), and symmetric powers. [GaussianModel/TensorProducts/Main.lean:17–23](/Users/chriswilson/yephworking/github/gln/GaussianModel/TensorProducts/Main.lean:17) supplies these via geometric Weil inequalities/fibre products/zeros.

[Functoriality/TensorProducts/Assembly/Main.lean:4–8](/Users/chriswilson/yephworking/github/gln/Functoriality/TensorProducts/Assembly/Main.lean:4) assembles `AutomorphicRepresentation.Joint`, tensor functoriality and arbitrary base change. The wider Functoriality machinery is phrased in conventional local/adelic representation-theoretic terms: local Langlands, Whittaker spaces, Rankin–Selberg integrals, converse theorems, cyclic base change, automorphic induction, cuspidality criteria.

[Functoriality/AllFields/Statement.lean:26–32](/Users/chriswilson/yephworking/github/gln/Functoriality/AllFields/Statement.lean:26) packages local Langlands/correspondence uniqueness, isobaric and rigid transfer, tensor and symmetric power transfer, all-field base change and induction, strong Artin and Artin L-functions; [Functoriality/AllFields/Main.lean:48](/Users/chriswilson/yephworking/github/gln/Functoriality/AllFields/Main.lean:48) assembles the End statement from induction/weak base-change ingredients, while other inputs are furnished by imported instances/theorems. Ram6 in :9–13 has explicit alternatives (rank<=6 OR a tempered local place OR other conditions). Do not summarize that isolated clause as unqualified full all-rank temperedness; the separate GaussianModel Ramanujan statement is unqualified at unramified places under its cusp-form definition.

### 9. Eigenvalue 1/4 Maass algebraicity

[AutomorphicForms/EigenvalueOneQuarter/Statement.lean:8–13](/Users/chriswilson/yephworking/github/gln/AutomorphicForms/EigenvalueOneQuarter/Statement.lean:8) defines smooth, bounded, cuspidal, Dirichlet-character automorphic Maass forms with Laplace eigenvalue exactly 1/4. :19–22 defines the conclusion: nonzero simultaneous Hecke eigenforms at positive level have algebraic Hecke eigenvalues over Q for every positive integer n.

This says the eigenvalues satisfy some nonzero rational polynomial. It does not say they are rational, small degree, integral without normalization, or that an efficient polynomial reconstruction algorithm is furnished. Also distinguish Laplace eigenvalue 1/4 (a fixed differential spectral value) from the varying arithmetic Hecke eigenvalues a_n.

### 10. Additional Gaussian branches and implications

[GaussianModel/Varieties/Statement.lean:14–23](/Users/chriswilson/yephworking/github/gln/GaussianModel/Varieties/Statement.lean:14) constructs equivariant Weil cohomology whose Frobenius traces count points, Tate conditions and RH statements; [GaussianModel/Varieties/Main.lean:10–18](/Users/chriswilson/yephworking/github/gln/GaussianModel/Varieties/Main.lean:10) assembles existence and Hasse–Weil consequences. [GaussianModel/ArthurParameters/Main.lean:10](/Users/chriswilson/yephworking/github/gln/GaussianModel/ArthurParameters/Main.lean:10) extends the Ramanujan-style statement to an Arthur form for split reductive groups. Arakelov modules track heights, norms, lattices and real/finite places. [GaussianModel/RationalPoints/Main.lean:10–12](/Users/chriswilson/yephworking/github/gln/GaussianModel/RationalPoints/Main.lean:10) links point and zero characterizations in its own generalized setting; do not translate its names into a blanket algorithm for solving every Diophantine equation.

**If correct, these branches make possible (deductions):** a common structural description of automorphic prime data; systematic transport under tensor, symmetric power and field change; sharp spectral bounds; strong prime-sum cancellation and compact-group statistical laws; broad analytic control of attached L-functions; and formal reuse of the intermediate geometry across ranks and number fields. None of these existential/analytic statements alone gives a practical polynomial-time algorithm, a general numerical constructor, or a finite-data proof of an L-function identity.

### Suggested teaching sequence and visuals

1. One polynomial mod several primes → local observations.
2. A 2x2 matrix and eigenvalues → characteristic polynomial/eigenvalue multiset.
3. Euler factor det(I-A p^-s)^-1 → local-to-global L-function.
4. Tensor/Sym² diagram with explicit products and direct-sum decomposition.
5. Rank probability toy: sets → coordinate subspaces → normalized rank → flags/tails.
6. Log-scale flow picture: t shifts by log 2, log 3, log 5, with compact phases above.
7. The architecture diagram: Gaussian readings + arithmetic heights → theta codes → covers/flow group → representations ↔ automorphic forms; intersection/Hodge sign → Ramanujan + RH; compact groups → Sato–Tate.
8. Advanced details: generalized fields, sheaves, slopes, shtukas, intersection pairings, all-field transfer.

For a small standalone Python visualization use unit circle points for alpha,beta; tensor products as pairwise angle sums; histogram of 2cos(theta) with theta sampled with density proportional to sin² theta to illustrate SU2 Haar semicircle. Uniform theta instead produces an arcsine law, not the semicircle; this is a common mistake. Mark generated samples as toy Haar samples, not computed Satake coefficients from the repository.

### The two foundation theorems and the RH proof spine

#### Theorem A: a continuous Riemann–Roch realization theorem

Exact front door [GaussianModel/Foundations/Statement/Curves.lean:19](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Statement/Curves.lean:19): every AnyCode has a derived Family.Solution, a code c' on the solution, sheaves, and Sections sigma, preserving the family and satisfying tensor, generation and exactness properties (:10–17). Derived here is **not merely a rewording**: [GaussianModel/Foundations/RiemannRoch/Statement.lean:32–40](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/RiemannRoch/Statement.lean:32) permits conservative extensions and rescaled ultralimits. Family.Solution (:39–47) explicitly records the terms, logarithmic shifts xi_n, rescaling exp(xi_n), an ultralimit and actual section spaces.

The objects called H0 and H1 begin as variational quantities, not initially dimensions of independently supplied cohomology vector spaces:

[GaussianModel/Foundations/Sheaves/Slopes/Basic.lean:9–11](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Sheaves/Slopes/Basic.lean:9)

H0(F',F;w)=sup_{F'<=G<=F} [height(F')-height(G)+w(rk(sat G)-rk(sat F'))],

H1=H0-[height(F')-height(F)+w(rk(sat F)-rk(sat F'))].

Thus the analogue of the Euler-characteristic/Riemann–Roch relation is :55:

H0-H1 = -height(F)+w*rk(sat F) (when F'=0).

The slope distribution gives a particularly intuitive exact form for saturated pairs, [GaussianModel/Foundations/Sheaves/Slopes/Steps.lean:195–199](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Sheaves/Slopes/Steps.lean:195):

H0(w)=integral max(lambda+w,0) dnu(lambda),
H1(w)=integral max(-lambda-w,0) dnu(lambda).

**Illustrative slope toy:** slopes [-2,-1,3] with rank weights [0.2,0.3,0.5] have total rank 1 and degree 0.8. At w=0, H0=1.5, H1=0.7, difference=0.8; at w=1, H0=2.0, H1=0.2, difference=1.8. This is a weighted ReLU applied to a slope spectrum. It illustrates the formula; it is not an actual code computed from the repository.

Sections are the realization step: [GaussianModel/Foundations/RiemannRoch/Defs.lean:38–63](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/RiemannRoch/Defs.lean:38) supplies constant spaces T(k,w) of real rank w and Gamma(k,F); its key identity at :57–59 is

rk(Gamma(k,F) intersect T(k,w))=H0(0,F;w).

This turns an optimization/slope prediction into the size of a geometrically coherent section object, respecting intersections, pullbacks, constants, tensor products, widths, generation and controlled exactness. **Analogy:** the optimizer's predicted capacity becomes an actual compatible vector space of solutions, and the theorem proves the realization survives extensions and limits.

Visible construction [GaussianModel/Foundations/RiemannRoch/Main.lean:85–110](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/RiemannRoch/Main.lean:85): choose finite tolerance stages for a dense sequence of flow points; build conservative factors preserving required slopes/ranks; rescale heights by exp(xi_n); take a model ultralimit; the approximation tolerances vanish; the resulting family is resolved and supplies sections. The section-space instance begins at line 85. [GaussianModel/Foundations/Assembly/CurveTheorems.lean:42–47](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Assembly/CurveTheorems.lean:42) obtains Theorem A from this machinery and inherits the code.

#### Theorem B: geometric kernels, translated graphs and tiny bumps

Exact statement [GaussianModel/Foundations/Statement/Curves.lean:61–67](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Statement/Curves.lean:61): for a faithful Lipschitz code on an abelian Lie flow with independent prime classes, the derived family has a curve, sheaves, places, Riemann–Roch sections, graph kernels, graph realizations and arbitrarily small good bumps.

A kernel K_k(psi) encodes a nonnegative compactly supported profile psi. Its dimension law at :23–31 is

rk(K_k(psi) intersect T(k,w))=max(w-integral psi,0).

This is a clean constraint-counting formula: begin with available rank w, impose mass integral psi of constraints, truncate at zero. Max of profiles corresponds to intersection of kernels; translating the profile corresponds to a geometric translation. Actual graph/order data and sections then give a bounded-height realization. A good bump (:46–52) is continuous, positive at identity, balanced under inversion/log scale, and comes with a height bound. Arbitrarily small supported bumps (:54–59) let the theory localize every character at the identity.

[GaussianModel/Foundations/Assembly/CurveTheorems.lean:76–94](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Assembly/CurveTheorems.lean:76) assembles Theorem B. A second category-theoretic formulation appears in [GaussianModel/Foundations/Statement/MainTheorems.lean:57–64](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Statement/MainTheorems.lean:57), with two rescaled limits and SectionSpaces/Kernels. These are formulations of the same architecture, not interchangeable bare identifiers: there are several different things named TheoremB throughout the repo.

#### Crossing → Bezout → prime inequality

[GaussianModel/Foundations/Orbits/Bezout.lean:18–43](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Orbits/Bezout.lean:18) uses section rank lower bounds and kernel intersections to bound total independent periodic crossing conditions by the heights of two kernel bundles. Its theorem `bezout` (:37 onward) is a generalized Bezout budget: too many intersection constraints require too much height/complexity. `IsBump.crossings` then converts this into an orbit-correlation bound.

[GaussianModel/Foundations/Orbits/Theorems.lean:10–13](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Orbits/Theorems.lean:10) shows sufficiently good primes correspond to powers of periodic orbits. :17–24 gives orbit sums bounded by main term + C*sqrt(scale), and independent prime classes allow the analogous prime bound. :35–36 packages the Weil inequality using arbitrarily small bump supports.

Do not conflate this **arithmetic orbit-crossing count** with [GaussianModel/Foundations/PlanarCrossing/Main.lean](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/PlanarCrossing/Main.lean). The latter supplies a separate foundational Seed.claim from planar graphs, cutting/drawing, circuits, sorting networks, packing and surface machinery. [GaussianModel/Foundations/Assembly/RiemannHypothesis.lean:16](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Assembly/RiemannHypothesis.lean:16) feeds that Seed.claim into an initial charged-bit-model construction, which starts the whole existence chain. It is another proof ingredient, not a picture of primes crossing in the plane.

#### Theta/WeilBound → classical RH, with the analytic bridge named

[GaussianModel/Foundations/Theta/Main.lean:16–23](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Theta/Main.lean:16): large matrices + charge marks construct a faithful Lipschitz code after a rescaled ultralimit. :33–38 gets one for every nonzero level. :41–44 ensures every unitary idele-class character factors through one such flow quotient. :46–49 applies CodesGiveWeil to obtain WeilBound K.

[GaussianModel/Foundations/Theta/WeilInequality.lean:12–18](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Theta/WeilInequality.lean:12) starts the conversion: choose a sufficiently fine flow quotient for a character; choose a small bump so the character is almost constant on its support; form an autocorrelation; the balanced-bump integral becomes a square of its mass. Pulling this to ideles gives precisely the test-function prime inequality needed for complex analysis.

The analytical engine is not left implicit: [GaussianModel/Foundations/Hecke/WeilInequality.lean:129–139](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Hecke/WeilInequality.lean:129) proves `WeilBound.residue_eq_zero` for 1/2<Re(s)<1 via analytic Laplace/Mellin transforms and nonvanishing Mellin test factors. [GaussianModel/Foundations/Hecke/Poles.lean:89](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Hecke/Poles.lean:89) turns vanishing residue obstruction in that strip into RH for the character. [GaussianModel/Foundations/Hecke/Main.lean:16–18](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Hecke/Main.lean:16) does Dirichlet/Hecke characters over Q and then ordinary Riemann zeta. Real-zero bootstrap over fields is supplied in [GaussianModel/Foundations/Hecke/RealZeros.lean](/Users/chriswilson/yephworking/github/gln/GaussianModel/Foundations/Hecke/RealZeros.lean), which supplies a substantive additional step for general number fields.

**Interpretation of the square-root scale:** set X=exp(t). A forbidden zero with real part beta>1/2 would contribute an X^beta-sized mode to the appropriate transformed prime statistic; localized test functions and the Weil bound allow only O(sqrt X) excess of the relevant type. The code's formal route uses residues and transforms to make this precise. The heuristic is not itself a proof and raw prime-counting errors can include logarithms/smoothing issues.

#### Points are zeros: exact meaning and assumptions

[GaussianModel/RationalPoints/Statement/Theorems.lean:17–30](/Users/chriswilson/yephworking/github/gln/GaussianModel/RationalPoints/Statement/Theorems.lean:17) defines H1 k N H as a complex Hilbert space densely spanned by classes of generalized rational points, with a height pairing, additive sum and a unitary flow U. Translation of a point class scales by sqrt(exp(pos z)) times U(z). The toy source elliptic equation is y²=x³-x in **commuting endomorphisms of L.M**, not simply ordinary rational pairs.

At :61–62, HasOrder(pi,m) ties the order of an attached L-function at 1/2-i*t_pi to an irreducible spectral component. `PointsAreZeros` (:152–155) says the point construction, duality and multiplicity **upper bounds** are available. `ZerosArePoints` (:157–160) additionally requires characteristic zero and Hard L; it supplies `ZerosArePoints2` (:142–146), which upgrades multiplicities to equality, identifies spectral eigen-multiplicity with the analytic order of completed zeta, and gives quaternionic structure J²=-1.

So the mathematically useful interpretation is a **spectral realization of zeros by a Hilbert space generated by generalized arithmetic point classes**, conditional on the specified hard ambient structure, not a literal ordinary rational point for each decimal zero, nor an algorithm to enumerate all rational solutions of arbitrary equations. [GaussianModel/RationalPoints/Main.lean:10–12](/Users/chriswilson/yephworking/github/gln/GaussianModel/RationalPoints/Main.lean:10) assembles both directions and existence of a Hard example.

## B. Arithmetic, reciprocity, motives, and p-adic Hodge theory

### 1. Main conceptual map

The arithmetic branches organize a dictionary between four descriptions of one arithmetic object:

1. polynomial equations or varieties over a number field F;
2. matrix-valued symmetries `rho: Gal(Fbar/F) -> GL_n(Q_lbar)`;
3. a compatible collection of local Frobenius characteristic polynomials `P_v(T)`;
4. automorphic representations/forms with matching Hecke/Satake spectral data.

The common exchange format is a degree-n polynomial at almost every prime. This is a useful software analogy: different implementations expose the same prime-indexed spectral interface. It is an analogy, not a claim that the repository produces an efficient compiler between these representations.

The exact broad dictionary is in [Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean](/Users/chriswilson/yephworking/github/gln/Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean):

- lines 13–18: `IsIrreducibleGeometric` = continuity + irreducibility + finite set of ramified prime ideals + de Rham condition;
- lines 24–27: `Matches` identifies roots of the transported characteristic polynomial of inverse Frobenius with Hecke parameters at all but finitely many primes;
- lines 40–47: `ReciprocityFor` contains automorphic→Galois existence, Galois→automorphic existence, uniqueness on both sides, and full compatibility;
- lines 51–53: `Reciprocity` quantifies over all number fields represented in the ambient algebraic closure, primes l, and positive ranks.

Important convention: sources often use inverse of the residue-field power Frobenius. When writing a toy matrix example, declare your chosen Frobenius convention and use it consistently. Weight shifts and Tate twists also change powers of q. The repository is careful about these normalizations.

### 2. First-principles ladder for an engineer

#### Rings, fields, number fields, primes

A field is a domain where every nonzero value has an inverse. A number field F is a finite extension of Q, e.g. Q(sqrt(2)). Its ring of integers generalizes Z. Prime ideals are the correct generalized primes. A residue field at v is finite of size q_v, which need not itself be prime: q_v=p^f.

A completion changes which errors count as small. For the l-adic metric, divisibility by a high power of l means small error. Agreement modulo l^k is analogous to matching a growing prefix of l-adic digits. `Q_l` is not finite-precision arithmetic; finite quotients are computational windows into a complete field.

For example inverses of 3 modulo 5,25,125,625 are 2,17,42,417. Each is compatible with the previous modulo its modulus. They are progressively accurate approximations to 1/3 in Q_5.

#### Galois groups and representations

A polynomial can have multiple roots in an algebraic closure. A Galois automorphism permutes these roots while preserving every arithmetic relation over the base field. The absolute Galois group simultaneously records symmetries of every finite algebraic extension.

A representation turns this huge symmetry object into finite matrices preserving multiplication: rho(gh)=rho(g)rho(h). Conjugating every matrix by one invertible matrix changes basis, not the representation's essential content. Trace and characteristic polynomial are basis-independent summaries.

Irreducible means there is no nonzero proper vector subspace preserved by all matrices. Semisimple means a direct sum of irreducible pieces. These are distinct: indecomposable need not be irreducible, and a general representation need not be semisimple.

#### Frobenius and inertia

Over an algebraic closure of a residue field of size q, x -> x^q is the canonical Frobenius symmetry; on the residue field itself it is the identity. A Frobenius element lifts it to the global symmetry group. Inertia is the subgroup acting trivially on residue data. A representation is unramified at v when inertia acts trivially. Then the characteristic polynomial of Frobenius is well-defined independent of lift and conjugacy choices.

Direct source: [Motives/SquareRootCancellation/Statement.lean:9–13](/Users/chriswilson/yephworking/github/gln/Motives/SquareRootCancellation/Statement.lean:9) defines Frobenius and inertia by congruences sigma(x)-x^p and sigma(x)-x. Lines 19–21 require continuity and trivial inertia at all sufficiently large primes.

#### The spectral fingerprint and Euler products

At a good prime, write eigenvalues alpha_v,1,...,alpha_v,n. Set

`L_v(s)=det(I-rho(Frob_v) q_v^(-s))^(-1)=product_j(1-alpha_v,j q_v^(-s))^(-1)`.

The global L-function multiplies all these local contributions. Local factors are finite algebra; the global infinite product and its continuation are complex analysis. The prime-indexed characteristic-polynomial family is the common fingerprint connecting arithmetic and automorphy.

Repository Euler product definition: [Motives/Weights/Statement.lean:125–126](/Users/chriswilson/yephworking/github/gln/Motives/Weights/Statement.lean:125). A completed L-function also needs finite exceptional local factors, conductor, and Gamma factors at infinite places. [Reciprocity/FontaineMazur/Automorphy/HasseWeil/Statement.lean:23–34](/Users/chriswilson/yephworking/github/gln/Reciprocity/FontaineMazur/Automorphy/HasseWeil/Statement.lean:23) writes these explicitly.

#### Automorphic side

A single classical modular form is the familiar low-rank special case. Generally one considers functions on adelic GL_n with invariance, smoothness, growth, and cuspidality properties. Hecke operators form a commuting family at unramified primes. Simultaneous eigenvalues package into Satake parameters, a multiset of n complex numbers.

Analogy: solve the same problem in an arithmetic basis (Galois matrices) or a spectral basis (joint eigenvectors of operators). Cuspidal automorphic constituents match irreducible arithmetic constituents. Isobaric sums play the role of direct sums of constituents.

### 3. Concrete finite-image example

Take f(x)=x^3-2. Its three roots have permutation symmetries S_3. Permutation matrices act on C^3; the diagonal line is trivial and its complementary plane x+y+z=0 is the two-dimensional standard representation. At p other than 2 and 3, the number of roots mod p equals the number of fixed points of the Frobenius permutation. Its trace on the standard plane is therefore `#roots-1`.

These independently computed educational values are not repository computations:

| p | roots of x^3=2 mod p | Frobenius cycle | standard trace | standard characteristic polynomial | L_p(2) |
|---|---|---|---:|---|---:|
| 5 | [3] | transposition | 0 | T^2-1 | 1.001602564102564 |
| 7 | [] | 3-cycle | -1 | T^2+T+1 | 0.9796001631986944 |
| 31 | [4,7,20] | identity | 2 | (T-1)^2 | 1.002084418402778 |

For p=7, eigenvalues are exp(2*pi*i/3) and exp(-2*pi*i/3), so denominator is 1+7^(-s)+7^(-2s).

```python
for p in (5, 7, 31):
    roots = [x for x in range(p) if (x**3 - 2) % p == 0]
    print(p, roots, len(roots)-1)
```

This illustrates Frobenius/trace/Euler-factor data. It is not a proof of Langlands reciprocity or of an L-function's global analytic properties.

### 4. Finite-image Artin versus general geometric representations

[Reciprocity/LocalLanglands/Compatibility/Statement.lean:87](/Users/chriswilson/yephworking/github/gln/Reciprocity/LocalLanglands/Compatibility/Statement.lean:87) defines an Artin-type representation to be unitary and trivial on the absolute Galois subgroup of a finite number field extension. This is a finite quotient of the Galois group. Lines 88–93 define full local matching, Artin type automorphic forms, and Strong Artin.

[ArtinConjecture/GaloisFields/Statements/MainTheorems/StrongArtinDedekind.lean:13–14](/Users/chriswilson/yephworking/github/gln/ArtinConjecture/GaloisFields/Statements/MainTheorems/StrongArtinDedekind.lean:13): irreducible Artin representations give cusp forms with exact Artin compatibility. Lines 18–22 formulate Artin holomorphy and entire quotient of Dedekind zeta functions. Lines 23–30 give the unramified Hecke formulation, with zero infinitesimal character at infinity. These are repository statements, not a declaration that all are independently conventional theorems.

A general l-adic geometric representation may have infinite image. Its arithmetic finiteness is instead continuity, finite ramification, and p-adic Hodge conditions at l. Broad every-field automorphy statement:

[Reciprocity/FontaineMazur/Automorphy/NumberFields/Statement.lean:13–28](/Users/chriswilson/yephworking/github/gln/Reciprocity/FontaineMazur/Automorphy/NumberFields/Statement.lean:13):

- positive rank;
- continuous and irreducible;
- finitely many ramified prime ideals;
- de Rham;
- then, after a cyclotomic/Tate twist, a unitary tempered cuspidal automorphic object matching all finite places and infinity, with matching Hodge weights.

The theorem wrapper [Reciprocity/AllWeights/Assembly/MainTheorems/Reciprocity.lean:9](/Users/chriswilson/yephworking/github/gln/Reciprocity/AllWeights/Assembly/MainTheorems/Reciprocity.lean:9) asserts `EveryField ∧ PureOverEveryField`; its definitions are [Reciprocity/AllWeights/AutomorphicForms/Descent/Statement.lean:7–10](/Users/chriswilson/yephworking/github/gln/Reciprocity/AllWeights/AutomorphicForms/Descent/Statement.lean:7).

Do not confuse finite image, finite inertia image, and finitely many ramified primes. They are three different properties.

### 5. Potential automorphy, soluble layers, deformation and patching

These branches contain a major proof architecture, not just theorem names.

[ArtinConjecture/AllFieldsProofs/Statements/MainTheorem/Defs.lean](/Users/chriswilson/yephworking/github/gln/ArtinConjecture/AllFieldsProofs/Statements/MainTheorem/Defs.lean):

- `HasProPImage` (lines 24–26) says a basis exists in which matrices are congruent to identity modulo the maximal ideal;
- `IsOrdinaryRegularWeight` (lines 41–49) imposes strictly ordered Hodge weights and local upper-triangular structure with explicitly prescribed diagonal characters;
- `Constituent` (lines 51–55) is a genuine stable subquotient, not merely an eigenvalue;
- `IrrOpen` says irreducible after every finite base extension;
- `Belongs` means an automorphic form of matching weight and Weil–Deligne local data exists;
- near the end, `OrdinaryPotentialAutomorphy` states that an ordinary regular irreducible representation becomes automorphic after a finite Galois extension; in a prepared pro-p situation that extension can have p-power degree.

[ArtinConjecture/AllFieldsProofs/Statements/MainTheorem/Reductions.lean:12–93](/Users/chriswilson/yephworking/github/gln/ArtinConjecture/AllFieldsProofs/Statements/MainTheorem/Reductions.lean:12) spells out the assembly plan: prepare pro-p image; pass to stable irreducible constituents; preserve weights and unramifiedness under restriction; solve rank one; combine finitely many extensions in a compositum; propagate automorphy by base change. Lines 107–123 explicitly use towers whose successive degrees are p.

Pedagogical interpretation: work in a larger field where local structures are easier to coordinate, prove the desired identity there, then descend through manageable extension layers. This is analogous to temporarily adding a richer intermediate representation in a compiler, but field extension is exact algebra, not a numerical relaxation.

Deformation rings parameterize nearby matrix representations satisfying relations. Hecke rings parameterize compatible operator eigensystems. The goal of a patching argument is to force the arithmetic point into the support of the automorphic module/complex: there must actually be automorphic data at that point, rather than mere matching formal dimensions.

Concrete evidence:

- [ArtinConjecture/GaloisFields/Families/Patching/FamilyRing.lean:9–14](/Users/chriswilson/yephworking/github/gln/ArtinConjecture/GaloisFields/Families/Patching/FamilyRing.lean:9) requires a complete local Noetherian Hecke scalar-extension ring and a family of points separating its elements; lines 27–40 construct Hecke polynomials and approximating forms.
- [ArtinConjecture/GaloisFields/Families/Patching/ComplexesExistence.lean:11–18](/Users/chriswilson/yephworking/github/gln/ArtinConjecture/GaloisFields/Families/Patching/ComplexesExistence.lean:11) assembles family complexes from level occurrence and scalar-operator statements; lines 23–46 coordinate good levels by ultrafilter eventuality; lines 54–88 choose level data and match form points coherently.
- [ArtinConjecture/AllFields/Assembly/Patching.lean:59–85](/Users/chriswilson/yephworking/github/gln/ArtinConjecture/AllFields/Assembly/Patching.lean:59) transports zero-rank and null-homotopy statements through products/base change. Lines 134–149 show finite approximating quotient stages and compatible limiting coefficients.
- [ArtinConjecture/AllFields/Assembly/Support/Main.lean:90–138](/Users/chriswilson/yephworking/github/gln/ArtinConjecture/AllFields/Assembly/Support/Main.lean:90) proves a `Sees` support conclusion, reducing identities through Artinian local quotients and comparing Hecke coefficients.

Useful analogy: a family of finite snapshots must agree on all transition maps; patching constructs one global object carrying their compatible invariants. It resembles an inverse-limit/consistency construction, not assembling unrelated approximate experiments. Ultrafilters encode coherent limiting behavior; their use here should not be advertised as an executable algorithm.

### 6. Weights and purity

A pure weight-w representation has each complex conjugate of each good Frobenius eigenvalue of absolute value q^(w/2). This is a scale law. Divide eigenvalues by q^(w/2) to put them on the unit circle. That normalization links arithmetic growth to unitary/tempered spectral behavior.

Exact `IsPure` definition: [Motives/Weights/Statement.lean:16–18](/Users/chriswilson/yephworking/github/gln/Motives/Weights/Statement.lean:16), including algebraicity of eigenvalues and the same complex norm for every conjugate. `MostlySmall` is density-one integer trace growth O(p^theta), lines 55–57. The file formulates upgrading density-one bounds to bounds at each sufficiently large good prime (`MostPrimesBoundEveryPrime`, lines 60–63), purity of irreducible subquotients (lines 71–75), and independence of l (lines 86–93, and 197–199 for number fields).

The common coefficient-polynomial system is key to independence of l: matrices over Q_2 and Q_3 are different realizations, but their good-prime characteristic polynomials come from the same coefficient field.

Sato–Tate source [Motives/Weights/Statement.lean:128–142](/Users/chriswilson/yephworking/github/gln/Motives/Weights/Statement.lean:128): maximal compact group associated to algebraic relations of the Galois image, with normalized characteristic-polynomial statistics converging to Haar averages. A generic SU(2) semicircle is only one special case; the repository definition allows varying compact groups and joint distributions (lines 174–195).

### 7. Square-root cancellation and Riemann statements

[Motives/SquareRootCancellation/Statement.lean:31–34](/Users/chriswilson/yephworking/github/gln/Motives/SquareRootCancellation/Statement.lean:31) defines a logarithmically weighted prime sum with a structured main term and error

`O(x^(theta+1/2) * (log x)^C)`.

Lines 36–41 formulate trace cancellation and identify the main-term multiplicity with an appropriate cyclotomic component in the semisimple case. Lines 52–56 give the particularly concrete root-count statement: for any monic irreducible integer polynomial, the weighted root count over primes differs from x by `O(sqrt(x) log(x)^C)`. Lines 58–62 handle products of elliptic-curve traces.

This is stronger than saying individual values are small. A sequence can have bounded individual terms while adding coherently. Cancellation says that, after removing the arithmetic invariant/main term, signed contributions balance at a square-root scale up to logarithms.

[Reciprocity/FontaineMazur/Automorphy/HasseWeil/Statement.lean:8–41](/Users/chriswilson/yephworking/github/gln/Reciprocity/FontaineMazur/Automorphy/HasseWeil/Statement.lean:8) formulates a completed L-function from pure integral Frobenius data with an entire completion, functional equation, zeros on Re(s)=1/2 after unitary normalization, and pole multiplicities controlled by Tate constituents. Lines 28–34 contain the Euler product, gamma/conductor/bad factors, functional equation, and zero condition. The usual unnormalized center for pure weight w is (w+1)/2; the displayed normalized statement has center 1/2.

[Reciprocity/FontaineMazur/Conclusions/Automorphy.lean:10–14](/Users/chriswilson/yephworking/github/gln/Reciprocity/FontaineMazur/Conclusions/Automorphy.lean:10) provides theorem wrappers for pure representations being automorphic over Q, exact matching at good primes, and Hasse–Weil. [Reciprocity/LocalLanglands/Compatibility/Statement.lean:97](/Users/chriswilson/yephworking/github/gln/Reciprocity/LocalLanglands/Compatibility/Statement.lean:97) calls the automorphic global version `GrandRiemann`.

Interpretation: if the stated theory is correct, it replaces ad hoc analytic properties of each arithmetic L-function with a uniform spectral mechanism, giving strong prime-counting and distribution statements through common structure. It does not itself establish efficient numerical evaluation or computational complexity improvements.

### 8. Motives and abelian-variety reconstruction

A motive can be introduced pedagogically as the shared arithmetic information that different cohomology theories realize. The source implements explicit systems, weights, Frobenius data, and reconstruction; avoid claiming that every file named Motives implements a full general category of all classical motives.

[Motives/Shtukas/Statement/RankTwoEllipticCurves.lean:10–19](/Users/chriswilson/yephworking/github/gln/Motives/Shtukas/Statement/RankTwoEllipticCurves.lean:10) defines `RationalSystem`: irreducible rank-two representations for every prime q, common integer Frobenius traces a_v, cyclotomic determinant, finite common bad set, continuity and trace growth. Lines 24–30 spell out a Tate-module realization via torsion points. Lines 38–40 require point counts q_v+1-a_v. Lines 44–55 distinguish quaternionic realization, split systems yielding elliptic curves, real embedding realization, and a split-eigenvalue criterion.

[Motives/Shtukas/AbelianVarieties/Statement/Main.lean:9–16](/Users/chriswilson/yephworking/github/gln/Motives/Shtukas/AbelianVarieties/Statement/Main.lean:9) defines Theorem B(l): a semisimple unramified-almost-everywhere representation with density-one O(q^(1/2)) integer traces splits into a finite-image summand and a remaining summand whose positive direct-sum multiple is a Tate module of an abelian variety.

This is a reconstruction principle from arithmetic spectral data to geometry. The finite-image piece reflects weight zero and the abelian variety part weight one. The source says a direct-sum multiple; do not simplify it to 'the entire representation is exactly one abelian variety Tate module'.

[Motives/Shtukas/AbelianVarieties/Statement/Main.lean:35–55](/Users/chriswilson/yephworking/github/gln/Motives/Shtukas/AbelianVarieties/Statement/Main.lean:35) additionally defines newforms as compatible rank-two systems satisfying an analytic cuspidal condition and formulates occurrence in abelian varieties and quaternionic multiplication.

Proof entry points:

- [Motives/AbelianVarieties/MainTheorems.lean:8–21](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/MainTheorems.lean:8) proves existence of its model and bundles Theorem B(2), rational-system quaternionic realization and newform occurrence/quaternionic realization.
- This intermediate result takes `AbelianVarietyHypotheses`; [Motives/Shtukas/AbelianVarieties/Statement/Hypotheses.lean:9–12](/Users/chriswilson/yephworking/github/gln/Motives/Shtukas/AbelianVarieties/Statement/Hypotheses.lean:9) lists number-field abelian-variety theorems, a Hodge structure and moduli with pairing/curves. The later classical-results assembly supplies the needed infrastructure internally and proves the final reconstruction conclusion; the closure is traced in Appendix D below.
- [Motives/AbelianVarieties/Shtukas/Abelian/Main.lean:15–30](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/Shtukas/Abelian/Main.lean:15) reduces weight-one occurrence to reference moduli data, Hodge comparison, positivity, and then derives Theorem B and newform statements.
- [Motives/AbelianVarieties/Shtukas/Abelian/Defs.lean:35–57](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/Shtukas/Abelian/Defs.lean:35) introduces bounded-degree/bounded-height moduli points with approximately multiplicative representations into homology matrices, compatibility with Galois action and commutant control; `Glued` gives arbitrarily strong approximation as B^(-kappa).
- [Motives/AbelianVarieties/BaseExistence/Main.lean:13–35](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/BaseExistence/Main.lean:13) constructs a shared Gaussian/cover model tied to actual prime Frobenius data, using saturated realizations, ground extensions, and packets.

### 9. The novel-looking Gaussian/shtuka substrate

The reading-space construction gives a particularly direct connection to data engineering.

[Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean):

- line 14: `ent(q)=average_x log(|Omega|/|equivalence class of x|)`;
- line 16: a coordinate chart is a bijection `Omega -> product_k Omega/q_k`;
- line 22: independent Gaussian coordinates with variance ent(q_k);
- lines 26–33: each finite underlying set has a complete rank lattice and Gaussian flags;
- lines 58–83: rank total 1, symmetry/product rules, and a realization of Gaussian measurable events whose rank is Gaussian probability;
- lines 76–77: distance between readings is bounded by `10000 sqrt(2 ent(q meet q')-ent(q)-ent(q'))` for equipartitions.

An equivalence relation is a data reading/feature: two records are equivalent if the feature cannot distinguish them. Refinement means more information. For two independent fair bits, each bit reading has entropy log 2 and their common refinement has entropy log 4; Gaussian coordinate variance is log 2. This is an exact finite toy of the entropy/chart definitions, not the whole arithmetic model.

[Motives/AbelianVarieties/Shtukas/PrimesAndReadings/Defs.lean:42–98](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/Shtukas/PrimesAndReadings/Defs.lean:42) extends this to a HeightedPlaceSystem with height, prime places, reduction at depth Delta, prime/Haar measure law, Liouville inequality, exact product independence, and a Harder–Narasimhan averaging operator respecting coordinate changes and sums.

[Motives/AbelianVarieties/Shtukas/Statement/RepresentationHasShtuka.lean:30–47](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/Shtukas/Statement/RepresentationHasShtuka.lean:30) defines ShtukaOf as scale-compatible low lattices in an algebra spanned by Galois matrices. Frobenius changes scale by p^j with conjugation (lines 36–40); Frobenius is short according to trace-growth exponent theta (line 41); uniqueness and algebra/trace duality are explicit (42–47). Lines 49–54 formulate existence of such a shtuka from semisimple Galois data with integer trace growth.

This source's number-field shtuka is an internal lattice/scale/Frobenius structure. Do not present it as literally the standard function-field shtuka definition. The conceptual kinship is Frobenius-related geometric data transported between scales.

Interpretation: finite information/partition geometry is made into a continuous metric/rank setting where Gaussian probability, arithmetic heights and Frobenius can be compared. This supplies a common environment in which trace-growth constraints can force algebraic/geometric realizations. That is a structural bridge rather than a replacement of ordinary logic or arithmetic.

### 10. p-adic Hodge theory as a local type system

At v above l, unramified Frobenius data alone is insufficient. The l-adic representation must have a compatible differential/filtration structure. Period rings are comparison environments in which complicated Galois actions can be trivialized or understood.

[PadicHodgeTheory/PeriodRings/Defs.lean:11–23](/Users/chriswilson/yephworking/github/gln/PadicHodgeTheory/PeriodRings/Defs.lean:11) constructs A_inf from Witt vectors of a pretilt, inverts p, completes at the kernel of Fontaine theta to obtain B_dR^+, takes fractions for B_dR, and defines a filtration. Lines 42–66 construct divided-power/crystalline and semistable subrings, including logarithmic periods.

The key admissibility condition in lines 79–85 says there is an invertible matrix M over the period ring with

`rho(g) * g(M) = M`.

Thus a basis over the comparison ring consists of Galois-invariant vectors. This resembles finding a change-of-coordinates adapter that reveals the representation's structured local type. Crystalline, semistable, de Rham are precise nested admissibility conditions, not numerical smoothness heuristics.

[PadicHodgeTheory/PeriodRings/PeriodRingProperties.lean:50–90](/Users/chriswilson/yephworking/github/gln/PadicHodgeTheory/PeriodRings/PeriodRingProperties.lean:50) assembles Galois action, Frobenius, embedding into de Rham ring, a Kummer cocycle, and the cyclotomic period into one compatible structure. Lines 95–120 split a matrix into controlled eigenvalue/filtration data. The branch also includes Sen theory, Tate–Sen methods, Robba rings, local-to-global constructions, monodromy and almost-purity tools.

In [Reciprocity/RegularWeight/Statements/EndStatements/GlobalReciprocity.lean:46–51](/Users/chriswilson/yephworking/github/gln/Reciprocity/RegularWeight/Statements/EndStatements/GlobalReciprocity.lean:46), `RegGeom` explicitly combines representation continuity, finite ramification, de Rham/potential crystalline/semistable local conditions, Hodge–Tate weights, and regularity (distinct weights). Lines 63–80 make Hecke/Frobenius matching and weight normalization explicit. Lines 142–147 formulate a bidirectional correspondence with uniqueness.



The global arithmetic-to-de Rham theorem has a precise, stronger input than mere continuity. [PadicHodgeTheory/DeRham/Global/Statement.lean:9–24](/Users/chriswilson/yephworking/github/gln/PadicHodgeTheory/DeRham/Global/Statement.lean:9) assumes continuity, a finite exceptional set with trivial inertia outside it, characteristic polynomials over a fixed number field, algebraic integrality of their coefficients, one pure weight under every complex embedding, and semisimplicity. Its conclusion is the period-ring invariant-span condition `IsDeRham`. The theorem wrapper is [PadicHodgeTheory/DeRham/Global/Main.lean:6–7](/Users/chriswilson/yephworking/github/gln/PadicHodgeTheory/DeRham/Global/Main.lean:6), and [Results/Main.lean:198–201](/Users/chriswilson/yephworking/github/gln/Results/Main.lean:198) assembles it with the global dictionary. Appendix D gives the exact assumptions and the converse arithmetic/geometric direction.

### 11. Care with theorem status

- `def SomeClaim : Prop := ...` declares the theorem's type/specification. A separate `theorem ... : SomeClaim := ...` proves it in the repository. Many files named Conditional state bridge implications later discharged in assembly. Do not infer final conditionality just from a filename.
- A middle-stage theorem [Reciprocity/AllWeights/Assembly/MainTheorems/Reciprocity.lean:5–7](/Users/chriswilson/yephworking/github/gln/Reciprocity/AllWeights/Assembly/MainTheorems/Reciprocity.lean:5) takes an infinitesimal-character comparison claim. The repository later supplies that claim from its established transfer theorem: [Results/Clauses/RankinSelbergFromTransfers.lean:4](/Users/chriswilson/yephworking/github/gln/Results/Clauses/RankinSelbergFromTransfers.lean:4), [Results/Clauses/SecondPart.lean:12](/Users/chriswilson/yephworking/github/gln/Results/Clauses/SecondPart.lean:12). The final assembly therefore supplies this intermediate comparison input internally.
- The intermediate abelian-variety wrapper displays a hypothesis package. The later [Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Main.lean:7–11](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Main.lean:7) proves the final Theorem B and companion conclusions; [Results/Main.lean:211–221](/Users/chriswilson/yephworking/github/gln/Results/Main.lean:211) consumes them. Appendix D traces this closure.
- The original Lean tree is predominantly noncomputable theorem/definition source. The Python shown here is newly created educational code, not a repository algorithm.

## C. Geometry, heights, differential equations, and finiteness

### Unifying interpretation

The main arithmetic dictionary relates geometry, Galois actions, automorphic spectra, and prime-indexed L-functions. These branches add three inverse/reconstruction directions and two finiteness directions:

* **Anabelian geometry:** recover a curve, a map of curves, or a rational point from its arithmetic covering symmetries.
* **p-curvature:** recover global algebraic solutions of a differential equation from compatible finite-characteristic behavior.
* **Periods and Mumford–Tate:** identify the same algebraic symmetries in complex analytic period data and p-adic/Galois data.
* **abc/Vojta:** bound the arithmetic information content of solutions using ramification, distinct prime support, discriminants, and geometric differential forms.
* **Zilber–Pink:** classify unexpectedly large intersections with loci carrying extra symmetry, with effective bounds in some versions.
* **Resolution/flattening:** regularize geometric inputs so the preceding constructions behave well under coordinates, specialization, and base change.

That ordering is my interpretation. The actual imports have many cross-links: e.g. the anabelian reciprocity law imports abelian-variety and de Rham machinery; abelian uniform bounds import Siegel Zilber–Pink constructions; Zilber–Pink imports height/isogeny statements.

### 1. Anabelian geometry

#### First principles

A finite étale cover is locally a finite collection of indistinguishable sheets without branching. Continuing sheets around loops permutes them. The fundamental group encodes all compatible such permutations. The étale fundamental group is the profinite version: an inverse limit of finite symmetry groups.

For a curve X over a number field K, the arithmetic group contains both geometric covering information and the action of field symmetries:

`1 → π₁(X over Kbar) → π₁(X) → Gal(Kbar/K) → 1`.

An engineer's analogy: retain the entire protocol of finite covers, their maps, and how the base field acts, rather than just one data table or one checksum. A single abelianization loses commutators; the complete noncommutative protocol can retain far more structure.

The repository expresses many curve objects via function fields: finitely generated extensions of transcendence degree one with no hidden algebraic constants. [AnabelianGeometry/SectionConjecture/Statement/FunctionFields.lean:11–13](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/SectionConjecture/Statement/FunctionFields.lean:11) makes the field finite over k(t) and relatively algebraically closed in its constants. Lines 20–23 define regular differential forms and genus. Lines 29–33 construct the maximal unramified extension outside selected places and its automorphism group.

#### What the repository states

**Section conjecture.** [AnabelianGeometry/SectionConjecture/Statement/Schemes.lean:88–96](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/SectionConjecture/Statement/Schemes.lean:88) states, over every number field, that for a smooth proper geometrically connected curve of genus at least 2, rational points correspond bijectively to geometric conjugacy classes of continuous sections of the arithmetic fundamental group projection. [AnabelianGeometry/SectionConjecture/Statement/Main.lean:10](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/SectionConjecture/Statement/Main.lean:10) supplies the theorem. The corresponding function-field theorem is [AnabelianGeometry/SectionConjecture/Statement/FunctionFields.lean:35–44](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/SectionConjecture/Statement/FunctionFields.lean:35): a compatible section uniquely stabilizes a place. The proper and genus hypotheses matter; do not paraphrase this as an arbitrary-variety result.

A rational point gives a compatible action of field symmetries on every finite cover's fiber. The claimed converse says that this abstract compatibility datum comes from an actual point. This is an inverse semantics result: a consistent implementation of the covering protocol is representable by geometry.

**Pro-p reconstruction/Hom theorem.** [AnabelianGeometry/ProPGrothendieckConjecture/Statement.lean:28–29](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/ProPGrothendieckConjecture/Statement.lean:28) defines sub-p-adic fields as fields embeddable into a finitely generated extension of Q_p. Lines 40–46 state the Hom conjecture for nonabelian pro-p curve groups with p odd: a suitable continuous open homomorphism compatible with constants comes from a unique K-algebra embedding of function fields. Topological, ramification, finite-generation, transcendence-degree-one, and constant-compatibility conditions are explicit. [AnabelianGeometry/ProPGrothendieckConjecture/Main.lean:13–20](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/ProPGrothendieckConjecture/Main.lean:13) supplies the local surface criterion, sub-p-adic case, Hom theorem, and examples.

[AnabelianGeometry/ProPGrothendieckConjecture/IsomorphismStatement.lean:4–14](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/ProPGrothendieckConjecture/IsomorphismStatement.lean:4) strengthens this to unique geometric isomorphisms for the indicated quotients. It is not a claim that an arbitrary abstract group determines an arbitrary algebraic variety.

**Surface group shape.** [AnabelianGeometry/ProPGrothendieckConjecture/Statement.lean:13–16](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/ProPGrothendieckConjecture/Statement.lean:13) encodes the standard relation product_i [a_i,b_i]=1 together with its universal mapping property into finite p-groups. In genus g this gives 2g generators and one relation. Lines 18–26 use an alternating pairing (second homology) and inertia action as an arithmetic recognition signal. Lines 35–37 characterize when a quotient arises from a unique complete curve.

**Anabelian reciprocity.** [AnabelianGeometry/ReciprocityLaw/Statement.lean:44–62](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/ReciprocityLaw/Statement.lean:44) bundles the equivalence of:

1. the group extension being the extension of a curve;
2. being a curve locally at density-one places with finite ramification;
3. satisfying curve-like local weights and nonfinite layer conditions;
4. having Weil-number layers;
5. having automorphic layers.

All are inside the repository's `Extension` and hyperbolicity definitions. Layers exist at every open subgroup. For a realized curve the reciprocity bundle further gives compatibility across primes and one common family of automorphic forms (`:47–57`). [AnabelianGeometry/ReciprocityLaw/Main.lean:32](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/ReciprocityLaw/Main.lean:32) proves this bundle; `:34–36` proves examples on both sides, so not every hyperbolic extension is asserted to be a curve.

[AnabelianGeometry/ReciprocityLaw/StrongStatement.lean:14–28](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/ReciprocityLaw/StrongStatement.lean:14) states refinements without the finite-ramification condition and a one-place criterion: for an explicit surface presentation, geometric realization after choosing cusp data is equivalent to Hodge–Tate behavior plus curve realization at one completion after a finite extension. [AnabelianGeometry/ReciprocityLaw/StrongMain.lean:16–27](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/ReciprocityLaw/StrongMain.lean:16) supplies these refinements. Preserve the Hodge–Tate hypotheses.

#### Proof architecture visible in files

[AnabelianGeometry/ReciprocityLaw/Main.lean:15–30](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/ReciprocityLaw/Main.lean:15) assembles: existence of layers; equivalence of models and curve groups; local-to-global reconstruction; recognition from weights; recognition of abelian layers; base change and compatible reductions; and Hodge–Tate constituents. The layer route passes through Jacobians and de Rham comparison, not a direct attempt to write equations from a bare group presentation.

[AnabelianGeometry/AbsoluteGrothendieckConjecture/LocalTheoremFromWeights.lean:9–18](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/AbsoluteGrothendieckConjecture/LocalTheoremFromWeights.lean:9) assembles closed-surface classes, point classes, invariant kernels, graded Sen matrices, and plane splitting into local reconstruction theorems from weights zero and one. [AnabelianGeometry/AbsoluteGrothendieckConjecture/LocalTheoremCompleteCurves.lean:7–18](/Users/chriswilson/yephworking/github/gln/AnabelianGeometry/AbsoluteGrothendieckConjecture/LocalTheoremCompleteCurves.lean:7) supplies closed-surface tower and section statements, with separate no-node hypotheses for some smooth-curve conclusions. Do not collapse all these statements into one universal theorem without conditions.

The directory's distinctive intermediate objects include Kummer classes, differential modules, logarithms, Sen operators, jets, metabelian data, cover homology, and towers of levels. Pedagogical picture: extract linear/graded measurements from noncommutative coverings, recognize differential forms and periods, reconstruct geometry, then show uniqueness and functoriality.

#### Toy example (interpretation, not a repository algorithm)

For z ↦ z^n on C*, one circuit around the missing origin sends a chosen n-th root to exp(2πi/n) times that root. Compatible root rotations across all n give the profinite integers. For P¹ minus {0,1,∞}, loops about 0 and 1 need not commute; their commutator is information absent from a histogram of separate loop counts. The repository's arithmetic reconstruction uses much richer data, especially the Galois action and distinguished inertia/cusp structure.

### 2. abc, heights, and Vojta-style bounds

#### First principles

For a nonzero integer m, rad(m) multiplies each distinct prime divisor once. For example rad(2³3²)=6: it remembers prime support but forgets exponents. For a reduced rational u/v, logarithmic height is essentially log max(|u|,|v|), an arithmetic bit-length. A number field discriminant measures arithmetic ramification/complexity of the field.

[AbcConjecture/NumberFields/Foundations/Statement.lean:10–17](/Users/chriswilson/yephworking/github/gln/AbcConjecture/NumberFields/Foundations/Statement.lean:10) defines:

`a+b=c, a,b>0, gcd(a,b)=1 ⇒ c ≤ K(ε) rad(abc)^(1+ε)`

for every ε>0, and an effective version with a computable K indexed by ε=1/(n+1).

Example: 1+8=9, rad(72)=6, quality log(9)/log(6)≈1.2263. abc does not demand quality ≤1 for every triple: it permits a constant depending on ε. The point is that additive relations restrict how large prime exponents can collectively become relative to distinct prime support.

#### Repository results and exact strengths

[AbcConjecture/NumberFields/Foundations/Statement.lean:21–35](/Users/chriswilson/yephworking/github/gln/AbcConjecture/NumberFields/Foundations/Statement.lean:21) defines normalized logarithmic height and radical over number fields. For fixed field degree d and ε>0 it gives a uniform bound

`h(x) ≤ (1+ε) radical(x) + A(d,ε)(1+log |Disc(F)|)`, x≠0,1.

[AbcConjecture/NumberFields/Main.lean:11–12](/Users/chriswilson/yephworking/github/gln/AbcConjecture/NumberFields/Main.lean:11) proves `Uniform`. [AbcConjecture/NumberFields/Effective/Main.lean:25–39](/Users/chriswilson/yephworking/github/gln/AbcConjecture/NumberFields/Effective/Main.lean:25) supplies explicit constants, a tower bound, and `UniformEff` / `AbcQEff`. [AbcConjecture/NumberFields/Statement/Explicit.lean:12–14](/Users/chriswilson/yephworking/github/gln/AbcConjecture/NumberFields/Statement/Explicit.lean:12) records very large iterated-exponential constants. Explain “effective” as computably bounded, not practically fast.

There is also a sharper discriminant formulation in [AbcConjecture/NumberFields/SharpDiscriminant/Statement.lean:10–16](/Users/chriswilson/yephworking/github/gln/AbcConjecture/NumberFields/SharpDiscriminant/Statement.lean:10):

`h(x) ≤ (1+ε)(radical(x)+log |Disc(F)|/d)+C(d,ε)`.

This is a definition of the target proposition; the theorem supplying it must be distinguished from the definition itself.

#### Proof architecture from selected files

[AbcConjecture/NumberFields/Foundations/UniformReduction.lean:16–28](/Users/chriswilson/yephworking/github/gln/AbcConjecture/NumberFields/Foundations/UniformReduction.lean:16) introduces modular interfaces: bounded template calculus, passage to integral coordinates over a number field, and effective certificates. Lines 58–75 show those interfaces produce a height bound at degree d. Lines 88–107 synchronize bounds for finitely many templates and deduce the uniform theorem.

[AbcConjecture/NumberFields/UniformInequality/Assembly.lean:75–123](/Users/chriswilson/yephworking/github/gln/AbcConjecture/NumberFields/UniformInequality/Assembly.lean:75) explicitly argues by contradiction from an excessive height. It converts a hypothetical bad point into controlled integral data (`hF`, `PointIntegerData`), then invokes bounded calculus to find a prime and local data with strong vanishing. The imports and later assembly use Witt-vector polynomial certificates and order/degree gaps. The reliable high-level explanation is: turn an arithmetic bad point into a family of controlled polynomial relations; compare the amount of imposed local vanishing against available degree/height; derive incompatibility. “Product formula balances local sizes” is useful background, but do not claim that one visible file alone proves the full abc theorem.

[AbcConjecture/NumberFields/Effective/Main.lean](/Users/chriswilson/yephworking/github/gln/AbcConjecture/NumberFields/Effective/Main.lean) makes the interfaces concrete through computable correspondence bounds, rules at one prime, homogenization, scale control, integral coordinates, and certificates. Software analogy: a compiler pipeline that carries explicit resource bounds and proof certificates through each pass. That is my analogy.

#### Applications supported by branch structure

The tree contains curve height bounds, Vojta/Lang hyperbolicity, n-term sums, uniform boundedness, preperiodic-point bounds, Hall–Lang–Stark variants, and Serre uniformity. Each has its own exact statement. A responsible broad implication: arithmetic searches with known field/degree/geometric inputs can gain finite termination bounds, sometimes astronomically large. Do not equate an existence/height theorem with an efficient solver or a list of solutions.

### 3. Abelian varieties, periods, isogenies, Mumford–Tate

#### First principles

An elliptic curve is a one-dimensional abelian variety; a g-dimensional complex abelian variety looks analytically like C^g/Λ, where Λ is a lattice of rank 2g, plus the algebraic/polarization constraints that make it projective. Periods are integrals of differential forms along cycles, and arrange into the lattice matrix. Torsion is the system of finite points killed by multiplication by n. Galois acts on these finite sets compatibly; taking inverse limits gives p-adic representations.

An isogeny is a surjective group morphism with finite kernel. Complex periods, Hodge tensors, torsion/Galois tensors, and algebraic endomorphisms are different views of the same object. A recognition theorem says which linear symmetries come from algebraic maps.

[AbelianVarieties/UniformBounds/Basic.lean:29–31](/Users/chriswilson/yephworking/github/gln/AbelianVarieties/UniformBounds/Basic.lean:29) defines an integral lattice basis P and complex structure matrix j by `P*j = i*P`. Lines 21–27 define a rational Hodge Lie algebra, Riemann positivity, and bounded data.

#### Repository statements

[AbelianVarieties/UniformBounds/Statement.lean:42–75](/Users/chriswilson/yephworking/github/gln/AbelianVarieties/UniformBounds/Statement.lean:42) gives a common bound depending only on dimension g and field degree d for isogenies over the ground/algebraic closure fields, torsion Tate lifting, stable subgroup realization, a Galois-image type statement, torsion over a CM compositum, and constrained primes. It also gives finite bounded lists of endomorphism orders (`ColemanConjecture`, :64–66) and Hodge Lie-algebra/polarization data (`MumfordTate`, :68–71).

[AbelianVarieties/UniformBounds/Main.lean:114–116](/Users/chriswilson/yephworking/github/gln/AbelianVarieties/UniformBounds/Main.lean:114) supplies `coleman`, `mumfordTate`, and `galois`. The bound is explicitly

`(ack 6 (g+9) * d)^(ack 6 (g+9))`

at [AbelianVarieties/UniformBounds/Basic.lean:9](/Users/chriswilson/yephworking/github/gln/AbelianVarieties/UniformBounds/Basic.lean:9). This Ackermann-size bound makes the distinction between mathematical effectivity and computational feasibility vivid.

[AbelianVarieties/IsogenyEstimate/Statement.lean:50–53](/Users/chriswilson/yephworking/github/gln/AbelianVarieties/IsogenyEstimate/Statement.lean:50) defines a conventional-looking polynomial bound on a stable cyclic subgroup of a non-CM elliptic curve in terms of field degree and height of j. Lines 59–70 explain consequences of abc plus an isogeny estimate: first a bound-or-small-height alternative, then a non-CM bound. Theorems with `_OfAbc` are conditional interfaces until supplied with abc; preserve that distinction.

[AbelianVarieties/MumfordTate/ThetaModels/MumfordTateStatement.lean:17–26](/Users/chriswilson/yephworking/github/gln/AbelianVarieties/MumfordTate/ThetaModels/MumfordTateStatement.lean:17) states equality of the p-adic span of Hodge tensors with Tate tensors for the indicated abelian varieties, exponents, and periods. Lines 28–39 express the group equality through polynomial ideals after sufficiently large finite extension. This is a precise bridge between complex periods and arithmetic symmetries. The statement file is a definition; use the corresponding final assembled result for its theorem status.

#### Visible proof architecture

[AbelianVarieties/UniformBounds/Main.lean](/Users/chriswilson/yephworking/github/gln/AbelianVarieties/UniformBounds/Main.lean) assembles coherent residue properties, integral lattice bases, adjoints and averaging, Hermite reduction, small integral generators, small homomorphism spans, lattice isogeny bounds, discriminant bounds, trace relations, Hodge algebra bounds, marking transport, Zarhin's trick, and descent. This is a geometry-of-numbers and representation-theory route with explicit size bookkeeping.

The `PadicPeriodBound` subdirectories are not just conventional analytic period estimates: they include asymptotic families of large matrices, rank-negligible errors, Hadamard cones, integral triple systems, local/global systems, and jets. [AbelianVarieties/PadicPeriodBound/ConeSystems/ConeSystemStatements.lean:34–38](/Users/chriswilson/yephworking/github/gln/AbelianVarieties/PadicPeriodBound/ConeSystems/ConeSystemStatements.lean:34) defines “little” normalized by cardinality and “near matrix” by normalized rank of the difference. This can be explained to a data engineer as a low-rank error becoming negligible relative to the ambient size, but that analogy does not mean entrywise error is small. The branch's [AbelianVarieties/PadicPeriodBound/ConeSystems/Statement.lean:6–20](/Users/chriswilson/yephworking/github/gln/AbelianVarieties/PadicPeriodBound/ConeSystems/Statement.lean:6) applies the machinery to thinness of divisibility conditions on Ramanujan tau and related coefficient sequences.

### 4. Zilber–Pink / unlikely intersections

#### First principles

In an ambient variety of dimension N, generic independent conditions of codimensions r and s should leave dimension N−r−s. An intersection is atypical when its dimension is larger than this expectation. In moduli spaces, “special” means extra algebraic symmetry or extra rational relations, not merely a visually unusual point.

Repository definitions: [ZilberPink/Siegel/Statement.lean:14–20](/Users/chriswilson/yephworking/github/gln/ZilberPink/Siegel/Statement.lean:14) uses symmetric complex matrices with positive definite imaginary part (Siegel upper half space) and symplectic fractional-linear action. This parametrizes polarized complex tori/abelian varieties. Modular forms define algebraic loci (:22–42); rational Lie algebras define special loci (:44–54). Defect is dimension of the smallest special container minus dimension of the subvariety (:56–57). Optimal subvarieties minimize defect relative to larger containing subvarieties (:59–61). Atypical intersection is the strict dimension inequality at :63–65.

[ZilberPink/Siegel/Statement.lean:84–86](/Users/chriswilson/yephworking/github/gln/ZilberPink/Siegel/Statement.lean:84) states soundness, finiteness of optimal subvarieties, and finite containment of atypical loci for congruence subgroups. [ZilberPink/Siegel/Assembly/Main.lean:812–815](/Users/chriswilson/yephworking/github/gln/ZilberPink/Siegel/Assembly/Main.lean:812) supplies the theorem.

[ZilberPink/Shimura/Statement.lean:7–41](/Users/chriswilson/yephworking/github/gln/ZilberPink/Shimura/Statement.lean:7) presents general spaces using integral Lie lattices, Killing forms, domains, and arithmetic automorphisms. Lines 95–98 state the corresponding general Zilber–Pink result. This is representation/Lie algebra input, not a list of equations for every moduli space.

Effective Siegel version: [ZilberPink/SiegelEffective/Statement.lean:34–51](/Users/chriswilson/yephworking/github/gln/ZilberPink/SiegelEffective/Statement.lean:34) bounds the number and degree of optimal loci and the complexity of their least special containers in terms of equation degree δ, coefficient-field complexity D, level M, and dimension. Bounds use power towers and Ackermann functions. It is stronger than bare finiteness but not a promise of feasible enumeration.

**Conditional interfaces:** [ZilberPink/Tori/Statement.lean:61–79](/Users/chriswilson/yephworking/github/gln/ZilberPink/Tori/Statement.lean:61) makes the torus statements depend on `TermsRel`, a relative n-term height inequality. [ZilberPink/EllipticPowers/Statement.lean:59–67](/Users/chriswilson/yephworking/github/gln/ZilberPink/EllipticPowers/Statement.lean:59) makes elliptic-power finiteness depend on `LegendreCurveHypothesis`. These are the exact interfaces at the cited source locations; their hypothesis arguments remain part of those local statements.

#### Concrete toy example

Inside (C*)², consider x+y=1. Requiring both x and y to be roots of unity is much more restrictive than a generic point. If both have absolute value 1, then |1−x|²=1 gives 2−2 Re(x)=1, so x=e^{±iπ/3}; y is the conjugate. There are exactly two such points, both sixth roots. This illustrates the dimension heuristic and the finiteness of an exceptional intersection; it is not a proof of the general theorem.

Torus formalization [ZilberPink/Tori/Statement.lean:47–59](/Users/chriswilson/yephworking/github/gln/ZilberPink/Tori/Statement.lean:47) defines monomial relations `∏x_i^a_i=1`, their integral rank, and defect `n−relationRank−transcendenceDimension`. Engineering analogy: an unexpected rank drop signals hidden structural constraints; the theorem bounds the exceptional structures.

#### Proof architecture visible in selected files

[ZilberPink/Siegel/Assembly/Main.lean](/Users/chriswilson/yephworking/github/gln/ZilberPink/Siegel/Assembly/Main.lean) imports analytic sections, Ax–Schanuel ingredients, logarithmic derivatives, Lie spans, theta models, height bounds, Galois orbit controls, point counting, rational specialization, finite special sets, and formal finiteness. Broad strategy: too many constrained arithmetic points force a positive-dimensional analytic/algebraic relation; functional transcendence then forces special geometry; induct on dimension/defect. This is a pedagogical synthesis, not a line-by-line proof.

A concrete finiteness lemma is [ZilberPink/Shimura/Finiteness/Main.lean:13–25](/Users/chriswilson/yephworking/github/gln/ZilberPink/Shimura/Finiteness/Main.lean:13): integer matrices in a bounded entry box form a finite set, and bounded-denominator subspaces can be represented by such matrices. This is exactly the sort of bridge that turns a height/denominator estimate into a finite classification.

### 5. p-curvature and algebraicity of differential equations

#### First principles

Start with q(x)y'(x)=A(x)y(x), with rational/algebraic polynomial coefficients. A local power-series solution is generally transcendental. Reducing modulo p lets us compare repeated differentiation with characteristic-p identities. For an integrable connection ∇, p-curvature is the failure of `∇_D^p` to agree with `∇_{D^p}` in characteristic p. It measures a specifically arithmetic obstruction, distinct from ordinary analytic curvature.

[PCurvature/Statement/Curvature.lean:8–13](/Users/chriswilson/yephworking/github/gln/PCurvature/Statement/Curvature.lean:8) gives an executable-looking symbolic recurrence in polynomial matrices:

`H₀=I; Hₙ₊₁=q Hₙ'−n q' Hₙ+Hₙ A`.

Zero p-curvature means every coefficient of H_p is divisible by p. This recurrence is good material for a standalone Python teaching example.

[PCurvature/Statement.lean:9–16](/Users/chriswilson/yephworking/github/gln/PCurvature/Statement.lean:9) states that if this holds for every sufficiently large prime, then every formal solution after any field extension and Taylor expansion is algebraic. [PCurvature/Main.lean:6–12](/Users/chriswilson/yephworking/github/gln/PCurvature/Main.lean:6) gives the theorem and equivalent forms. Finite testing of a few primes is evidence for a pattern, not the all-large-primes hypothesis.

[PCurvature/GrothendieckKatz/Statement.lean:14–17](/Users/chriswilson/yephworking/github/gln/PCurvature/GrothendieckKatz/Statement.lean:14) gives Leibniz/integrability for connections; :42–45 defines the p-curvature matrix; the `GrothendieckConjecture` later in that file says zero p-curvatures iff a finite étale surjective cover trivializes the bundle connection. This is the algebraic-geometric form of finite monodromy. `KatzConjecture` at the end says the Lie algebra of the generic differential Galois group is the minimal algebraic Lie algebra containing the p-curvatures. [PCurvature/GrothendieckKatz/Main.lean:14–31](/Users/chriswilson/yephworking/github/gln/PCurvature/GrothendieckKatz/Main.lean:14) derives those global statements from its coordinate form.

#### Toy equations

For q=x, A=a (rank one), the recurrence gives H_n=a(a−1)…(a−n+1). For rational a=m/n, at primes not dividing n the residue a lies in F_p, so H_p=a^p−a=0. The solution y=x^{m/n} is algebraic: y^n=x^m. Example a=1/2 gives y²=x.

For q=1, A=1, every H_n=1, so the p-curvature test fails for every p; y=e^x is transcendental. This is a tiny exact contrast, well suited to Python using rational arithmetic and modular inverses. No theorem says zero at just one p is enough.

#### Proof architecture visible in files

[PCurvature/Conditional.lean:10–16](/Users/chriswilson/yephworking/github/gln/PCurvature/Conditional.lean:10) first obtains algebraic monodromy in an irreducible flat system from the hull theorem, then derives the general Grothendieck statement using `Units`. [PCurvature/Units/Main.lean:8–15](/Users/chriswilson/yephworking/github/gln/PCurvature/Units/Main.lean:8) establishes that final input by geometric-array and eigenvalue-ratio arguments. [PCurvature/Defs.lean](/Users/chriswilson/yephworking/github/gln/PCurvature/Defs.lean) defines arithmetic systems, controlled denominators, tame/Puiseux behavior, Betti structures, algebraic monodromy, and algebraicity of the fundamental solution.

The branch includes hull/jet geometry, zero estimates, Frobenius structures, monodromy, Dwork traces, Fredholm determinants, and finite/infinite state machine descriptions. [PCurvature/Units/Defs.lean:12–38](/Users/chriswilson/yephworking/github/gln/PCurvature/Units/Defs.lean:12) defines p-adic matrix machines on digit words and an automaticity condition; this is a real computational connection, though the machines can have infinite state index sets with decay controls. Avoid describing them all as ordinary finite automata.

### 6. Resolution, blowups, and flattening

This branch supplies conventional geometric infrastructure. A singularity can be separated into directional information by a blowup. For the cusp y²=x³, in the chart y=ux the strict transform is u²=x, which is smooth with parameter u; x=u²,y=u³. This illustrates one local step, not the complete normal-crossings resolution statement.

[AlgebraicGeometry/Resolution/Statement.lean:13–28](/Users/chriswilson/yephworking/github/gln/AlgebraicGeometry/Resolution/Statement.lean:13) defines effective Cartier ideals and blowups by their universal factorization property, then sequences of blowups. Lines 123–162 define a characteristic-zero resolution rule for reduced, quasi-compact, finite-type schemes: smooth final space, proper map, isomorphism over the original smooth locus, centers over singularities, and normal-crossing exceptional locus. It also requires compatibility with smooth maps of fixed relative dimension and field extensions.

[AlgebraicGeometry/Resolution/MainTheorem.lean:69–79](/Users/chriswilson/yephworking/github/gln/AlgebraicGeometry/Resolution/MainTheorem.lean:69) gives strong and weak resolution. Selected proof imports show principalization, maximal contact, affine embeddings, extraction, local-to-global gluing, and compatibility across two embeddings. This is a carefully functorial form of standard characteristic-zero resolution, not a claim of arbitrary positive-characteristic resolution.

Flattening has blowup/base-change/gluing, Chow and Nagata compactification files. Broad use: replace a family by a controlled modification on which fibers/modules behave uniformly; proper compactifications let local constructions be globalized.

### Suggested teaching order and implications

1. Polynomial equations, finite fields, prime reduction, heights as bit-length.
2. Finite covers, sheet permutations, inverse limits, Galois representations.
3. Curves, differentials, genus, Jacobians, periods and lattices.
4. Symmetry dictionaries: complex Hodge vs p-adic Tate; automorphic layers.
5. Reconstruction: sections ↔ points; pro-p group maps ↔ field maps.
6. Finiteness: abc height bounds; special loci and atypical intersections.
7. Differential equations: local formal solutions, p-curvature, monodromy, algebraicity.
8. Effective bounds and proof-carrying interfaces.

If the theory is correct, these branches jointly make it possible to recognize more geometry from arithmetic representations, translate local prime behavior into global structural conclusions, obtain explicit finiteness/search bounds for arithmetic problems, and identify algebraic differential equations via congruence constraints. None of that automatically supplies practical polynomial-time algorithms. The source repeatedly distinguishes existence, computability, explicit enormous bounds, and concrete constructions; these levels of computational access remain distinct.

## D. Final theorem closure and a precise reading route

### 1. The abelian-variety hypothesis package is closed internally

The intermediate [Motives/AbelianVarieties/MainTheorems.lean:10–13](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/MainTheorems.lean:10) exposes `AbelianVarietyHypotheses -> TheoremB 2` and related conclusions. Those are not the last word in this repository.

The later classical-results assembly proves the ingredients internally:

1. [Motives/Shtukas/AbelianVarieties/Statement/Hypotheses.lean:9–12](/Users/chriswilson/yephworking/github/gln/Motives/Shtukas/AbelianVarieties/Statement/Hypotheses.lean:9) defines the original package: number-field abelian-variety theorems, a Hodge structure, and moduli with pairing/curves.
2. [Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/SecondHypotheses.lean:26–29](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/SecondHypotheses.lean:26) defines `Known₂`: Faltings, a Masser–Wüstholz-type estimate, and controlled canonical lifts.
3. [Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/OfVojtaInequality.lean:8](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/OfVojtaInequality.lean:8) proves `Known₂` from `CanonicalLiftHeight.GaussLog`, using `PeriodTheorem.faltings`, `PeriodTheorem.masserWustholz`, and canonical lifts from the Gauss estimate.
4. [Motives/AbelianVarieties/ClassicalResults/Heights/CanonicalLifts/Main.lean:6](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/ClassicalResults/Heights/CanonicalLifts/Main.lean:6) proves `gaussLog : GaussLog` from `ThetaHeightTheory.gaussAll`; line 8 supplies canonical lifts.
5. [Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/OfSecondHypotheses.lean:8–16](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/OfSecondHypotheses.lean:8) turns Known₂ into Known₁ using versal-family, Siegel-family, curve, and half-twist results, then invokes `abelianVarieties₁`.
6. [Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/OfFirstHypotheses.lean:13–23](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/OfFirstHypotheses.lean:13) supplies number-field theorems from Faltings, completes moduli, and uses the Hodge untwisting route. The final route is not literally a single `AbelianVarietyHypotheses` constructor: it uses a more refined package and an untwisting proof, but it supplies the needed mathematical infrastructure.
7. **Final convenient wrapper:** [Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Main.lean:7–11](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Main.lean:7):

   - `known₂ : Known₂ := OfGauss.known₂ CanonicalLiftHeight.gaussLog`;
   - `abelianVarieties : TheoremB 2 ∧ RationalSystemQuaternionicRealization ∧ NewformOccurs ∧ NewformQuaternion`;
   - `abelian_main_theorem_ell_two : TheoremB 2`.

8. [Results/Clauses/AbelianVarieties/Assembly/ComparisonOfStatements.lean:39–43](/Users/chriswilson/yephworking/github/gln/Results/Clauses/AbelianVarieties/Assembly/ComparisonOfStatements.lean:39) transports Theorem B from the shtuka formulation to the Results formulation by preserving the summands and Tate-module realization.
9. **Top-level public theorem:** [Results/Main.lean:211–221](/Users/chriswilson/yephworking/github/gln/Results/Main.lean:211) states `weights_zero_one_iff_abelian_varieties`. Lines 216–221 explicitly consume the final `abelian_main_theorem_ell_two`, Faltings, and the bridge, with no additional user-supplied hypothesis package.

The repository's final assembly asserts the weight-zero/weight-one reconstruction result. Earlier interfaces factor it through explicit Hodge, moduli, and abelian-variety input packages that later files supply. The implication in the intermediate file is therefore not an outstanding assumption in the final result.

This identifies the status of the statement within the source dependency chain.

### 2. ArithmeticRepresentationsAreDeRham has substantial arithmetic hypotheses

The precise definition is [PadicHodgeTheory/DeRham/Global/Statement.lean:9–24](/Users/chriswilson/yephworking/github/gln/PadicHodgeTheory/DeRham/Global/Statement.lean:9). It quantifies over number fields F and E, a prime l, an embedding `j:E -> Q_lbar`, a natural-number weight w, a rank r, a representation rho, a finite exceptional prime-ideal set S, and polynomials `P_v(T)` in E[T]. It assumes:

1. **Continuity** of rho (line 13).
2. **Unramifiedness outside S:** inertia acts trivially there (lines 14–15).
3. **One common number-field polynomial interface:** at every v outside S, the inverse-Frobenius characteristic polynomial equals `P_v` mapped through j (lines 16–18).
4. **Integrality:** every coefficient of P_v is algebraically integral over Z (line 19).
5. **Purity of one weight:** for every complex embedding e of E, every root of e(P_v) has modulus `q_v^(w/2)` (lines 20–21).
6. **Semisimplicity:** every invariant subspace has an invariant complement (lines 22–23).

Conclusion: rho satisfies `FontaineMazurTheory.IsDeRham` (line 24).

This does **not** claim that continuity, finite ramification, or arbitrary bounded numerical traces alone imply de Rham.

The same definition is repeated at [Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Hypotheses.lean:9–24](/Users/chriswilson/yephworking/github/gln/Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Hypotheses.lean:9); its role is to certify that Galois representations constructed from integral pure automorphic spectral data are geometric.

The proof wrapper is [PadicHodgeTheory/DeRham/Global/Main.lean:6–7](/Users/chriswilson/yephworking/github/gln/PadicHodgeTheory/DeRham/Global/Main.lean:6), reducing the conclusion to local de Rham theorems. [PadicHodgeTheory/DeRham/Global/DeRhamOfAdmissible.lean:50–59](/Users/chriswilson/yephworking/github/gln/PadicHodgeTheory/DeRham/Global/DeRhamOfAdmissible.lean:50) explicitly accepts the argument list `hρ polynomials integral pure ss` and constructs the required arithmetic representation. [Results/Main.lean:198–201](/Users/chriswilson/yephworking/github/gln/Results/Main.lean:198) bundles the final conclusion with Fontaine–Mazur and global dictionary results.

What de Rham means here: [Reciprocity/FontaineMazur/DeRham/Statement.lean:24–30](/Users/chriswilson/yephworking/github/gln/Reciprocity/FontaineMazur/DeRham/Statement.lean:24) requires the invariants of the period-ring tensor product to span the full space, for each embedding into Q_lbar, with compatible local Galois actions and period-ring lifts. It is a comparison/invariant-basis condition, not ordinary continuity.

Useful distinction from the converse direction: [Reciprocity/FontaineMazur/DeRham/Statement.lean:34–51](/Users/chriswilson/yephworking/github/gln/Reciprocity/FontaineMazur/DeRham/Statement.lean:34) defines “GeometricRepresentationsAreArithmetic”: continuous + irreducible + finite ramification + de Rham implies, after a Tate twist, number-field integral pure Frobenius polynomials. Thus the repository relates two nontrivial finiteness notions in both directions.

### 3. Ten reading entries for arithmetic and reciprocity

This is a pedagogical order, not the Lean dependency build order. Each path is relative to the repository root.

| Order | File and entry line | Purpose |
|---|---|---|
| 1 | [Motives/SquareRootCancellation/Statement.lean:7](/Users/chriswilson/yephworking/github/gln/Motives/SquareRootCancellation/Statement.lean:7) | Start with Frobenius, inertia, traces, and concrete prime-sum claims; numerical experiments can mirror these definitions. |
| 2 | [Motives/Weights/Statement.lean:12](/Users/chriswilson/yephworking/github/gln/Motives/Weights/Statement.lean:12) | Learn invariant multiplicity, purity, integer trace growth, compatible systems, Euler products, and Sato–Tate in one vocabulary. |
| 3 | [Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean:13](/Users/chriswilson/yephworking/github/gln/Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean:13) | Read the bidirectional Galois/automorphic API: geometric reps, matching spectral polynomials, existence, uniqueness, local compatibility. |
| 4 | [Reciprocity/FontaineMazur/Automorphy/NumberFields/Statement.lean:13](/Users/chriswilson/yephworking/github/gln/Reciprocity/FontaineMazur/Automorphy/NumberFields/Statement.lean:13) | See the exact all-number-field Fontaine–Mazur/automorphy statement, including hypotheses, Tate twist, temperedness, and every-place compatibility. |
| 5 | [PadicHodgeTheory/PeriodRings/Defs.lean:11](/Users/chriswilson/yephworking/github/gln/PadicHodgeTheory/PeriodRings/Defs.lean:11) | Understand the local comparison adapter: period rings, filtrations, crystalline/semistable variants, and the matrix equation rho(g) g(M)=M. |
| 6 | [PadicHodgeTheory/DeRham/Global/Statement.lean:9](/Users/chriswilson/yephworking/github/gln/PadicHodgeTheory/DeRham/Global/Statement.lean:9) | Read exactly what arithmetic conditions suffice for de Rham; this prevents sweeping generalizations from theorem names. |
| 7 | [ArtinConjecture/AllFieldsProofs/Statements/MainTheorem/Reductions.lean:12](/Users/chriswilson/yephworking/github/gln/ArtinConjecture/AllFieldsProofs/Statements/MainTheorem/Reductions.lean:12) | Follow a high-level proof plan: pro-p preparation, constituents, rank one, composita, towers, and base change. |
| 8 | [Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean:14](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean:14) | Meet the unusual bridge: finite readings/partitions -> entropy -> independent Gaussians -> rank lattices/flags. |
| 9 | [Motives/AbelianVarieties/Shtukas/Statement/RepresentationHasShtuka.lean:30](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/Shtukas/Statement/RepresentationHasShtuka.lean:30) | Understand number-field shtuka as a lattice structure compatible with scale, Frobenius, multiplication and trace duality. |
| 10 | [Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Main.lean:7](/Users/chriswilson/yephworking/github/gln/Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Main.lean:7) | See reconstruction conclusions assembled: Theorem B, quaternionic realization, and newforms occurring in abelian varieties. Read the specifications in [Motives/Shtukas/AbelianVarieties/Statement/Main.lean](/Users/chriswilson/yephworking/github/gln/Motives/Shtukas/AbelianVarieties/Statement/Main.lean) alongside this short wrapper. |

For the concluding global view, [Results/Main.lean:190–230](/Users/chriswilson/yephworking/github/gln/Results/Main.lean:190) collects automorphic-to-Galois, arithmetic de Rham, weight-monodromy, Artin type, weights zero/one, and Hasse–Weil results. For the most comprehensive local/global interface, [Reciprocity/LocalLanglands/Compatibility/Statement.lean:39–110](/Users/chriswilson/yephworking/github/gln/Reciprocity/LocalLanglands/Compatibility/Statement.lean:39) describes the Langlands-group representation dictionary and its functoriality, induction, base change, Strong Artin, Ramanujan, and Grand Riemann consequences.

