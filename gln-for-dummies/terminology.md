# Terminology: a plain-language companion to gln

Use this as a lookup while reading [Understanding gln](understanding_gln.md). For the repository name, see [GLₙ / gln](#general-linear-group). Start with [associated spectra](#associated-spectra) and [L-functions](#l-function), then follow the [worked bridge](#worked-bridge) from a point count to a local factor. Use the [alphabetical index](#alphabetical-index) for other unfamiliar words.

These are entry-level explanations for the terms used in the learning guide, not replacement definitions for every Lean structure in the repository. Ordinary meanings come first; **repository-specific** meanings and overloaded terms are identified. We take the repository's results as accurate, preserve their hypotheses, and distinguish intuition from the exact source contracts.

## A five-second translation of the opening paragraph

> **Spectra:** the characteristic values or modes produced by the operation we are studying.
>
> **L-functions:** global analytic functions assembled from prime-by-prime arithmetic data, often using those local eigenvalues.
>
> **Associated:** there is a specified construction attaching this data to the object. Different constructions need not produce the same kind of spectrum or L-function.

## Notation you can look up immediately

| Notation | Read it as |
|---|---|
| \(\mathbb Z,\mathbb Q,\mathbb R,\mathbb C\) | Integers, rational numbers, real numbers, complex numbers |
| \(\mathbb F_p,\mathbb F_q\) | A finite field with p or q elements; q is a prime power |
| \(\mathbb Q_p,\mathbb Z_p\) | p-adic numbers and p-adic integers |
| \(\overline F\) | An algebraic closure of the field F |
| \(\mathcal O_F\) | The ring of integers of a number field |
| \(\mathrm{GL}_n(F)\) | Invertible n-by-n matrices with entries in F |
| \(\alpha,\lambda,\rho\) | Letter names; often an eigenvalue, scalar parameter, or representation/zero, depending on the sentence |
| \(\#S\), \(|S|\) | Number of elements of a finite set S; vertical bars on a number instead mean magnitude |
| \(\sum\), \(\prod\) | Add terms; multiply factors |
| \(\det\), \(\operatorname{tr}\) | Determinant; trace |
| \(\Re(s),\Im(s)\) | Real and imaginary parts of a complex number |
| \(\forall,\exists,\exists!\) | For every; there exists; there exists exactly one |
| \(P\Rightarrow Q\), \(P\Leftrightarrow Q\) | P implies Q; P and Q are equivalent |
| \(\in,\subseteq,\cap,\cup\) | Belongs to; is contained in; intersection; union |
| \(A\wedge B,A\vee B\) | Meet and join, often intersection and span for subobjects |
| \(\oplus,\otimes\) | Direct sum; tensor product |
| \(\ker,\operatorname{im}\) | Kernel; image |
| \(O(g(x))\) | Size bounded by a fixed constant times the indicated scale, in the stated range |
| \(\simeq,\cong\) | An indicated equivalence or isomorphism; check which structure it preserves |

## Term families

- [Start here: spectra and L-functions](#spectra-and-lfunctions)
- [Numbers, fields, and arithmetic symmetry](#arithmetic-basics)
- [Vectors, matrices, and representations](#linear-algebra)
- [Functions, probability, and transforms](#analysis-probability)
- [The repository’s ranked and Gaussian constructions](#ranked-constructions)
- [Geometry, local data, and global shape](#geometry)
- [Automorphy, motives, and geometric recognition](#langlands-motives)
- [Finiteness, notation, and proof language](#bounds-and-proofs)

<a id="alphabetical-index"></a>

## Alphabetical index

**A:** [Abelian variety / Jacobian](#abelian-variety) · [Adele / adelic](#adele) · [Algebraic / transcendental](#algebraic-transcendental) · [Algebraic closure](#algebraic-closure) · [Almost every prime / density one / sufficiently large](#quantifiers-over-primes) · [Anabelian geometry / section conjecture](#anabelian-section) · [Analytic / holomorphic / entire](#analytic) · [Analytic continuation](#analytic-continuation) · [Arithmetic / arithmetic object](#arithmetic) · [Arthur parameters](#arthur) · [Artin / geometric Galois representation](#artin-geometric) · [Associated spectra](#associated-spectra) · [Automorphic form / representation](#automorphic-form) · [Automorphic spectrum](#automorphic-spectrum)

**B:** [Base change / induction](#base-change-induction) · [Basis / dimension](#basis-dimension) · [Blowup / resolution of singularities](#blowup-resolution)

**C:** [Category / functor](#category-functor) · [Central limit theorem / convolution](#central-limit) · [Change of basis / conjugacy](#change-of-basis) · [Characteristic polynomial](#characteristic-polynomial) · [Cohomology](#cohomology) · [Compact](#compact) · [Compatible system](#compatible-system) · [Completed L-function](#completed-l-function) · [Completion](#completion) · [Complex number / complex plane](#complex-number) · [Conductor](#conductor) · [Connection / horizontal solution](#connection) · [Conservative extension / realization](#conservative-realization) · [Continuous spectrum](#continuous-spectrum) · [Cover / covering space](#cover) · [Critical line / critical center](#critical-line) · [Curve / genus](#curve-genus) · [Cusp form / cuspidal / unipotent](#cusp-form)

**D:** [Deformation / patching / potential automorphy](#deformation-patching) · [Degree / slope](#degree-slope) · [Determinant](#determinant) · [Differential form](#differential-form) · [Direct sum / positive multiple](#direct-sum) · [Dirichlet series](#dirichlet-series) · [Discriminant](#discriminant) · [Divisor](#divisor) · [Dual / contragredient](#dual)

**E:** [Effective / computable / feasible](#effective) · [Eigenvalue / eigenvector](#eigenvalue) · [Elliptic curve](#elliptic-curve) · [Entropy / conditional entropy / mutual information](#entropy) · [Euler product](#euler-product)

**F:** [Field](#field) · [Field extension](#field-extension) · [Finite field / residue field](#finite-residue-field) · [Flag / filtration](#flag-filtration) · [Flattening / compactification](#flattening-compactification) · [Flow / logarithmic position](#flow) · [Fontaine–Mazur](#fontaine-mazur) · [Fourier transform / spectral decomposition](#fourier-transform) · [Frobenius](#frobenius) · [Function / operator](#function-operator) · [Functional equation](#functional-equation) · [Functoriality](#functoriality) · [Fundamental group / profinite / pro-p](#fundamental-group)

**G:** [Galois group](#galois-group) · [Gamma factor / archimedean factor](#gamma-factor) · [Gaussian / normal distribution](#gaussian) · [GLₙ / gln (general linear group)](#general-linear-group) · [Good prime / bad prime](#good-bad-prime) · [Group / group action](#group)

**H:** [Haar measure / equidistribution](#haar-measure) · [Hecke operator / eigenform](#hecke-eigenform) · [Height](#height) · [Hodge sign / intersection bound / Bézout budget](#hodge-sign) · [Homomorphism](#homomorphism) · [Hypothesis / definition / theorem / corollary](#hypothesis-theorem) · [H⁰ / H¹](#h0-h1)

**I:** [Independence](#independence) · [Inertia / ramification / unramified](#inertia-ramification) · [Inner product / Hilbert space / unitary](#hilbert-space) · [Irreducible / constituent](#irreducible) · [Isobaric sum / multiplicity one](#isobaric-multiplicity) · [Isogeny](#isogeny) · [Isomorphism / equivalence](#isomorphism)

**K:** [Kernel / image / exactness](#kernel-image)

**L:** [L-function](#l-function) · [Langlands correspondence / reciprocity](#langlands-reciprocity) · [Laplace / Mellin transform](#laplace-mellin) · [Laplacian / Laplace eigenvalue / Maass form](#laplacian) · [Lean / Prop / proof object](#lean-prop) · [Limit / ultralimit](#limit-ultralimit) · [Lin / World](#lin-world) · [Local L-factor / Euler factor](#local-factor)

**M:** [Matrix](#matrix) · [Mean / variance / covariance](#moments) · [Measure / probability distribution](#measure-distribution) · [Moduli space / lattice](#moduli-lattice) · [Modulo / congruence](#modulo) · [Monodromy](#monodromy) · [Motive / realization](#motive) · [Multiset / multiplicity](#multiset-multiplicity) · [Mumford–Tate](#mumford-tate)

**N:** [Noncomputable](#noncomputable) · [Normalization](#normalization) · [Number field](#number-field)

**P:** [p-adic numbers](#p-adic) · [p-curvature](#p-curvature) · [Period / period lattice / Hodge structure](#period-hodge) · [Period ring / de Rham / crystalline / semistable](#period-ring) · [Place / local / global](#place) · [Polynomial / root](#polynomial) · [Prime number / prime ideal](#prime-ideal) · [Profile / kernel / bump](#kernel-profile) · [Projective / proper](#projective-proper)

**R:** [Radical / abc](#radical-abc) · [Ramanujan / tempered](#ramanujan-tempered) · [Rank / rank metric](#rank) · [Representation / character](#representation) · [Riemann hypothesis / RH-type statement](#riemann-hypothesis) · [Riemann zeta function](#zeta-function) · [Riemann–Roch](#riemann-roch) · [Ring](#ring) · [Ring of integers](#ring-of-integers)

**S:** [Satake parameters](#satake-parameters) · [Sato–Tate](#sato-tate) · [Scheme](#scheme) · [Section](#section) · [Selberg bound](#selberg) · [Semisimple](#semisimple) · [Sheaf](#sheaf) · [Shtuka](#shtuka) · [Site / reading / charged bit](#site-reading) · [Smooth / singular](#smooth-singular) · [Special locus / defect / atypical intersection](#special-defect) · [Spectrum](#spectrum) · [Spectrum of a ring: Spec(R)](#spectrum-of-ring) · [Square-root cancellation](#square-root-cancellation) · [Subspace / subobject / invariant](#subspace-subobject)

**T:** [Tate module / torsion](#tate-module) · [Tensor product / symmetric and exterior powers](#tensor-product) · [Theta family / arithmetic code](#theta-code) · [Trace](#trace)

**V:** [Variety](#variety) · [Vector / linear map](#vector-linear)

**W:** [Weight / purity / Tate twist](#weight-purity)

**Z:** [Zero, pole, and order](#zero-pole) · [Zilber–Pink](#zilber-pink)

**É:** [Étale](#etale)

<a id="spectra-and-lfunctions"></a>

## Start here: spectra and L-functions

[Related videos](media/video_library.md#lfunctions-rh) · [Back to index](#alphabetical-index)

<a id="associated-spectra"></a>

### Associated spectra

**The characteristic numbers or modes obtained from a specified operation attached to an object.** “Associated” just means “constructed from the object in a particular way”; it is not the name of one universal spectrum.

For example, a curve gives a Frobenius matrix at each good prime, and that matrix has eigenvalues. A different construction examines a differential operator on functions. The repository proves relationships between several such descriptions; the word “spectrum” alone does not establish those relationships.

| Where the word appears | What is being measured |
|---|---|
| **Frobenius spectrum** | A finite multiset of eigenvalues of the prime-associated matrix |
| **Hecke/Satake data** | Joint arithmetic eigenvalue data of a chosen automorphic eigenform, packaged at each good prime |
| **Automorphic spectrum** | The representation constituents in a space of automorphic functions, including multiplicities and sometimes continuous families |
| **Laplace spectrum** | Spectral values of a specified differential operator, with its domain and geometric conditions |
| **Slope spectrum** | The weighted slope distribution of a filtered/ranked object; this does not automatically assert an operator whose eigenvalues are those slopes |
| **Zero realization** | A specially constructed spectral model related by theorems to L-function zeros and their orders |

When the opening guide says “associated spectra,” read it as **the relevant spectral data attached by the particular construction under discussion**. See [spectrum](#spectrum), [automorphic spectrum](#automorphic-spectrum), and the [worked bridge](#worked-bridge).

<a id="l-function"></a>

### L-function

**A function that packages prime-by-prime arithmetic data so it can be studied with complex analysis.** In this guide, a good prime supplies a small polynomial or a matrix's eigenvalues. Those determine a [local factor](#local-factor); multiplying local factors in a region where the product converges gives the initial global function.

The simplest example is the [Riemann zeta function](#zeta-function):

\[
\zeta(s)=\sum_{n=1}^{\infty}n^{-s}
=\prod_{p\text{ prime}}(1-p^{-s})^{-1},\qquad\Re(s)>1.
\]

Here \(s\) is a complex input and the output is also complex. For richer objects, each prime contributes more elaborate local data. An **associated L-function** depends on the chosen representation or construction: standard, tensor-product, and symmetric-power L-functions can differ.

[Analytic continuation](#analytic-continuation), a [functional equation](#functional-equation), and information about [zeros and poles](#zero-pole) are additional analytic structure, not consequences of typing an infinite product. The formal analytic notion includes specified series/product and functional-equation properties. [LMFDB's reviewed definition](https://www.lmfdb.org/knowledge/show/lfunction).

**Engineering analogy:** a structured global encoding of local fingerprints. It is not automatically a lossless or uniquely reversible encoding of every original object.

<a id="spectrum"></a>

### Spectrum

For a finite square complex matrix, the **set of its eigenvalues**. If repetitions matter, retain a multiset: the diagonal matrix diag(2, 2, 3) has spectrum \(\{2,3\}\), with eigenvalue 2 occurring twice.

In infinite-dimensional settings, a spectrum can include values that are not eigenvalues. For a bounded operator \(T\), the precise criterion is that \(T-\lambda I\) has no bounded inverse defined on the whole space. Differential operators also require their domain to be specified. [MIT functional-analysis notes, Definition 214](https://live.ocw.mit.edu/courses/18-102-introduction-to-functional-analysis-spring-2021/8fb8d5c170f1613151aca71de21027bc_MIT18_102s21_full_lec.pdf#page=107).

This differs from algebraic geometry's [spectrum of a ring](#spectrum-of-ring).

<a id="continuous-spectrum"></a>

### Continuous spectrum

In self-adjoint examples, spectral values can occur without exact eigenvectors, while admitting increasingly accurate approximate eigenvectors; these belong to the continuous part. For example, multiplying a square-integrable function on \([0,1]\) by its coordinate, \((Tf)(x)=xf(x)\), gives an operator whose spectrum is the entire interval, even though it has no nonzero eigenfunctions.

An infinite-dimensional space need not have continuous spectrum. A **continuous-time flow** is another matter entirely: even a finite matrix can generate continuous-time evolution.

<a id="local-factor"></a>

### Local L-factor / Euler factor

**One prime's contribution to an L-function.** If its matrix \(A_p\) has eigenvalues \(\alpha_1,\ldots,\alpha_n\), the good-prime factor is

\[
L_p(s)=\det(I-p^{-s}A_p)^{-1}
=\prod_j(1-\alpha_jp^{-s})^{-1}.
\]

The expression is the **reciprocal** of a polynomial after substitution. Exceptional primes use the appropriate inertia/monodromy data. Over a number field replace \(p\) by the residue-field size \(q_v\).

<a id="euler-product"></a>

### Euler product

An infinite product indexed by primes, often the product of [local factors](#local-factor). Its initial meaning requires convergence; a finite product is only a finite approximation in that region. Multiplication over primes records arithmetic building blocks in a way related to unique prime factorization.

<a id="dirichlet-series"></a>

### Dirichlet series

An infinite sum \(\sum_{n\ge1}a_n n^{-s}\). The coefficients encode arithmetic information, and the input \(s\) controls scaling and oscillation. For zeta all coefficients are 1. The sum typically converges first in a right-hand region of the complex plane.

<a id="zeta-function"></a>

### Riemann zeta function

The L-function whose initial series is \(1+2^{-s}+3^{-s}+\cdots\). Its Euler product uses the local factor \((1-p^{-s})^{-1}\) at every prime. The continued function relates prime-number behavior to complex zeros. The term “zeta function” also names analogous counting functions for other objects.

<a id="completed-l-function"></a>

### Completed L-function

An L-function supplemented with the specified gamma and conductor factors so that its symmetry relation takes the appropriate form. It is a different expression from the bare Euler product. Prescribed poles may then be removed to obtain an entire function; completion alone does not mean that a function has no poles.

<a id="gamma-factor"></a>

### Gamma factor / archimedean factor

A factor built from the gamma function, which extends the factorial pattern to complex inputs. It records the real/complex-place part of an arithmetic object in a completed L-function. It does not come from an ordinary finite prime.

<a id="conductor"></a>

### Conductor

A measure of arithmetic complexity recording ramification or local irregularity, combined across primes. It contributes a scaling factor to the completed L-function. It is related to the bad-prime data but usually records more than the set of bad primes alone.

<a id="functional-equation"></a>

### Functional equation

An identity relating a function at one input to the same or a related function at a transformed input. In a unitary-normalized completed L-function, the transformation typically reflects \(s\) to \(1-s\), together with duality and the required factor. This is a symmetry statement, not a formula for every value.

<a id="analytic-continuation"></a>

### Analytic continuation

Extending a complex-analytic function beyond the region where its first formula converges, while preserving agreement on overlaps. The extension obeys strong analytic constraints. It does not make the original divergent sum converge in the ordinary sense. [Visual background](media/video_library.md#lfunctions-rh).

<a id="zero-pole"></a>

### Zero, pole, and order

A **zero** is an input where a function's output is zero. A **pole** is a specific kind of singularity, with leading behavior a nonzero constant divided by \((s-a)^m\) for a positive integer m near the point a. The **order** records the relevant power: \((s-a)^2\) has a zero of order 2 at \(a\).

<a id="critical-line"></a>

### Critical line / critical center

The vertical symmetry line relevant to an L-function's zero problem. In the unitary normalization used here it is \(\Re(s)=1/2\). For a pure arithmetic weight-\(w\) normalization the center shifts to \((w+1)/2\); for the elliptic-curve example it is 1. Always check the normalization and any twists.

<a id="riemann-hypothesis"></a>

### Riemann hypothesis / RH-type statement

A claim that the relevant nontrivial zeros lie on the specified critical line. Which L-function is involved, its normalization, its continuation, and the treatment of poles and trivial zeros are part of the statement. Local Frobenius eigenvalues lying on a normalized unit circle do not by themselves establish global RH.

<a id="square-root-cancellation"></a>

### Square-root cancellation

A bound saying many signed or oscillating contributions largely balance: after removing an appropriate main term, an error has roughly square-root rather than full-size growth, often with logarithmic factors. A bound on each individual contribution is a different statement from cancellation in their sum.

<a id="normalization"></a>

### Normalization

A specified change of scale or convention that makes objects comparable. For an elliptic curve's good-prime eigenvalues, dividing by \(\sqrt p\) converts their arithmetic size to magnitude 1. Normalizing eigenvalues shifts the corresponding L-function input; it does not change one theorem into an inconsistent one.

<a id="arithmetic-basics"></a>

## Numbers, fields, and arithmetic symmetry

[Related videos](media/video_library.md#arithmetic-galois) · [Back to index](#alphabetical-index)

<a id="arithmetic"></a>

### Arithmetic / arithmetic object

Here, the study of number systems, polynomial equations, and their behavior over rationals, number fields, and finite fields—not just doing elementary calculations. An arithmetic object can be a curve over the rationals or a system of Galois representations.

<a id="polynomial"></a>

### Polynomial / root

A finite sum of powers with coefficients, such as \(X^2+2X+5\). A **root** is an input making the polynomial zero. Roots depend on the allowed number system: this example has no real roots, but has complex roots \(-1\pm2i\).

<a id="ring"></a>

### Ring

A number-like system supporting addition, subtraction, and multiplication with familiar laws; division is not always possible. The integers form a ring because adding or multiplying integers stays inside it, while \(2/3\) is not an integer. Most rings in this guide are commutative: order does not affect multiplication.

<a id="field"></a>

### Field

A commutative number-like system where every nonzero value has a multiplicative inverse, so division by a nonzero value is possible. Rationals, reals, and complex numbers are examples. Integers modulo a prime form a finite field; modulo a composite number they generally do not.

<a id="number-field"></a>

### Number field

A finite-dimensional extension of the rational numbers, not a finite set. In \(\mathbb Q(\sqrt2)\), every value is \(a+b\sqrt2\) with rational \(a,b\). Two basis elements, 1 and \(\sqrt2\), make its field degree 2.

<a id="algebraic-transcendental"></a>

### Algebraic / transcendental

An element is **algebraic over a field** if it solves a nonzero polynomial with coefficients in that field. Otherwise it is transcendental over it. Thus \(\sqrt2\) is algebraic over \(\mathbb Q\). An algebraic number need not be rational. For functions, \(\sqrt x\) is algebraic over \(\mathbb Q(x)\) because \(y^2=x\).

<a id="field-extension"></a>

### Field extension

A larger field containing a specified smaller one with the same arithmetic on their common elements. Adjoining \(\sqrt2\) extends \(\mathbb Q\) to \(\mathbb Q(\sqrt2)\). The extension degree is its vector-space dimension over the smaller field. Extending the field changes which equations have solutions.

<a id="algebraic-closure"></a>

### Algebraic closure

A field extension containing roots for every nonconstant polynomial and consisting of algebraic elements over the starting field. It gives one common setting for all algebraic extensions. Its symmetries fixing the original field form the absolute Galois group.

<a id="ring-of-integers"></a>

### Ring of integers

The arithmetic analogue of \(\mathbb Z\) inside a number field: elements satisfying monic polynomial equations with integer coefficients. “Monic” means leading coefficient 1. Its prime ideals supply the generalized primes used for reduction and local observations.

<a id="prime-ideal"></a>

### Prime number / prime ideal

A prime integer is greater than 1 and has only 1 and itself as positive divisors. An ideal contains zero and is closed under addition and multiplication by any ring element. A **prime ideal** is a proper ideal (not the whole ring) that generalizes prime divisibility: if a product belongs to it, at least one factor does. In \(\mathbb Z\), multiples of 5 form the prime ideal \((5)\). One integer prime can split into several prime ideals in a number field.

<a id="modulo"></a>

### Modulo / congruence

Two integers are equal modulo \(m\) when their difference is divisible by \(m\). Thus \(12\equiv2\pmod5\). Reduction modulo a prime turns a global integer equation into an equation in a finite field, giving one local arithmetic observation.

<a id="finite-residue-field"></a>

### Finite field / residue field

A finite field has finitely many elements and still permits division by every nonzero element. Its size is a prime power \(p^f\). A residue field is obtained by reducing at a prime ideal. Reducing integers at \((5)\) gives \(\mathbb F_5\), with values 0 through 4 and arithmetic modulo 5.

<a id="place"></a>

### Place / local / global

A place specifies a way to measure size and complete a field: a finite-prime perspective or a real/complex one. **Local** means examining one such place; **global** means working over the whole number field. Local–global compatibility says specified global and local constructions agree; it does not automatically say arbitrary local data can be assembled globally.

<a id="completion"></a>

### Completion

Adding limits after choosing a distance rule, so Cauchy sequences have limits in the resulting space. Completing the rationals with ordinary distance gives the reals; with \(p\)-adic distance it gives \(\mathbb Q_p\). The same starting values can therefore lead to different completed fields.

<a id="p-adic"></a>

### p-adic numbers

Numbers built with the rule that a difference divisible by a high power of a fixed prime \(p\) is small. Compatible residues modulo \(p,p^2,p^3,\ldots\) describe a \(p\)-adic integer. The complete field \(\mathbb Q_p\) also allows denominators. It is infinite, not arithmetic at one fixed finite precision.

<a id="group"></a>

### Group / group action

A system of reversible operations closed under composition, with a do-nothing operation and an inverse for every operation. Rotations and permutations are examples. A **group action** specifies how these operations move or transform some objects while respecting composition.

<a id="homomorphism"></a>

### Homomorphism

A map preserving the relevant operations. A group homomorphism satisfies \(f(gh)=f(g)f(h)\). It can forget distinctions, unlike an isomorphism, which is reversibly structure-preserving. Representations are particular homomorphisms into groups of matrices.

<a id="galois-group"></a>

### Galois group

Reversible symmetries of a field extension that fix the base field and preserve arithmetic. Sending \(\sqrt2\) to \(-\sqrt2\) is a symmetry fixing rationals. The **absolute** Galois group organizes symmetries across all finite algebraic extensions at once. It concerns arithmetic relations among roots, not merely where roots sit on a graph.

<a id="inertia-ramification"></a>

### Inertia / ramification / unramified

Inertia is the part of local field symmetry invisible after passing to the residue field. A representation is **unramified** when inertia acts as the identity. Ramification is the corresponding extra local behavior. “Unramified almost everywhere” allows finitely many exceptional primes; it does not mean finite total representation image.

<a id="frobenius"></a>

### Frobenius

The symmetry \(x\mapsto x^q\) on an algebraic closure of a residue field of size \(q\), together with its appropriate lift into arithmetic symmetries. It fixes the residue field itself, but can act nontrivially on extensions. Its action through a representation produces the local matrix fingerprint. Authors may use Frobenius or its inverse.

<a id="good-bad-prime"></a>

### Good prime / bad prime

A good prime is one where the object has the regular reduction behavior required by the statement; a bad prime is exceptional. For the running elliptic curve, 2 and 23 are omitted from the simple point-count formula for good local data. Bad primes require appropriate local factors; they cannot simply be forgotten in the completed global object.

<a id="adele"></a>

### Adele / adelic

A single restricted product combining all real/complex and finite-prime completions of a number field. “Restricted” requires integrality at all but finitely many finite places. This coordinates local perspectives without allowing arbitrary nonintegral choices at infinitely many primes, and is the natural setting for many automorphic functions.

<a id="quantifiers-over-primes"></a>

### Almost every prime / density one / sufficiently large

**All but finitely many** permits a finite exceptional set. **Every sufficiently large prime** has that meaning for rational primes ordered by size. **Density one** permits an infinite exceptional set whose proportion tends to zero in the specified counting sense. The informal phrase “almost every” can refer to different notions, so check which one the source specifies. Checking several primes proves none of these infinite assertions by itself.

<a id="linear-algebra"></a>

## Vectors, matrices, and representations

[Related videos](media/video_library.md#linear-algebra) · [Back to index](#alphabetical-index)

<a id="vector-linear"></a>

### Vector / linear map

A vector is an element of a system where values can be added and multiplied by scalars. It can be a coordinate list, a function, or something more abstract. A linear map preserves these operations: \(T(av+bw)=aT(v)+bT(w)\). A matrix describes such a map once bases are chosen.

<a id="matrix"></a>

### Matrix

A rectangular table of coefficients used to transform vectors or record a linear relationship. For a square matrix, input and output have the same dimension. Matrix multiplication represents applying transformations in succession, and generally changing their order changes the result.

<a id="general-linear-group"></a>

### GLₙ / gln (general linear group)

For a field F, the general linear group GLₙ(F) consists of invertible n-by-n matrices with entries in F, using matrix multiplication. These are all reversible linear transformations of an n-dimensional vector space. GL₁(F) is the group of nonzero scalars; GL₂(F) uses invertible two-by-two matrices.

The repository name `gln` almost certainly spells GLₙ in plain text. The [root README](../README.md) explicitly identifies its mathematical program as Langlands reciprocity and related results for GLₙ over number fields. That is strong contextual evidence, rather than an explicit author statement about the name.

<a id="basis-dimension"></a>

### Basis / dimension

A basis is a set of independent building vectors from which every vector can be assembled uniquely. Dimension counts those basis directions. The plane has dimension 2 even though it contains infinitely many points. Dimension here is not a count of all available values.

<a id="subspace-subobject"></a>

### Subspace / subobject / invariant

A subspace is a collection of vectors closed under addition and scalar multiplication. It is **invariant** under an operation if the operation never sends a member outside it. A **subobject** is the more general structure-preserving notion of a part; the repository's selected ranked subobjects obey explicit laws beyond an arbitrary subset.

<a id="rank"></a>

### Rank / rank metric

For an ordinary linear map, rank counts the independent output directions. The repository also uses real-valued normalized ranks on subobjects: 30 dimensions out of 100 give rank 0.3. Its rank metric measures the rank of a join minus the rank of an intersection. This measures dimension disagreement, not the angle between subspaces.

<a id="kernel-image"></a>

### Kernel / image / exactness

The kernel consists of inputs sent to zero; the image consists of outputs actually produced. Rank–nullity balances these lost and retained directions. An exact sequence says the output of one map equals the kernel of the next, making precise where information is passed or lost.

<a id="eigenvalue"></a>

### Eigenvalue / eigenvector

An eigenvector is a nonzero vector changed by a linear map only by multiplication by a scalar; that scalar is its eigenvalue: \(Av=\lambda v\). For \(A=\operatorname{diag}(2,3)\), horizontal vectors are doubled and vertical vectors tripled. Over complex numbers, eigenvalues can encode rotation as well as scaling. [Visual explanation](media/video_library.md#linear-algebra).

<a id="trace"></a>

### Trace

The sum of a square matrix's diagonal entries. Over the complex numbers it also equals the sum of its eigenvalues, counting multiplicities, and does not change with the basis. For the running prime-5 example, the trace is \(-2\).

<a id="determinant"></a>

### Determinant

A scalar associated with a square matrix that measures volume scaling, including orientation over the reals. It is zero exactly when a finite square matrix loses invertibility. Over the complex numbers it is the product of eigenvalues counted with multiplicity. In our prime-5 example it is 5.

<a id="characteristic-polynomial"></a>

### Characteristic polynomial

The polynomial \(\det(XI-A)\) of a square matrix \(A\), where \(I\) does nothing. Its roots are the eigenvalues, with repetitions. It packages local spectral data independently of basis. It can lose information: two different, nonconjugate matrices can have the same characteristic polynomial.

<a id="multiset-multiplicity"></a>

### Multiset / multiplicity

A multiset ignores ordering but retains repetitions: \([2,2,3]\) differs from \([2,3]\). The multiplicity of 2 in the first is 2. Eigenvalue multiplicity, multiplicity of a representation constituent, and order of an analytic zero are related only by the appropriate definitions and theorems.

<a id="change-of-basis"></a>

### Change of basis / conjugacy

Describing the same linear action using different coordinate building blocks. The matrices are related by conjugation, \(A\mapsto P^{-1}AP\) for an invertible \(P\). A representation changes basis with the same \(P\) for every group element, not a separate unrelated choice each time.

<a id="representation"></a>

### Representation / character

A group action on a vector space by invertible linear maps, respecting multiplication. It turns abstract symmetries into matrices. For a finite-dimensional representation, the **character** is their trace as a function of the group element; a one-dimensional representation is also often called a character. Characters are not arbitrary text labels.

<a id="irreducible"></a>

### Irreducible / constituent

An irreducible representation is nonzero and has no smaller nonzero proper subspace preserved by every group action. It is a basic building block under such decomposition. A **constituent** is a piece occurring in the indicated subquotient/decomposition sense. Diagonalizing one matrix is not a test for irreducibility of the whole representation.

<a id="semisimple"></a>

### Semisimple

A representation that splits into a direct sum of irreducible pieces. It can contain several pieces and therefore be reducible. Some representations have extensions tying pieces together that prevent such a splitting; semisimplicity rules out that obstruction.

<a id="direct-sum"></a>

### Direct sum / positive multiple

Putting vector spaces or representations alongside one another, so dimensions and traces add. A positive direct-sum multiple \(V^{\oplus m}\) means \(m\) copies of \(V\), for a positive integer \(m\). A theorem realizing some multiple geometrically need not realize one copy in the same way.

<a id="tensor-product"></a>

### Tensor product / symmetric and exterior powers

A construction that makes bilinear combinations into linear data. If two matrices have eigenvalues \(\alpha_i\) and \(\beta_j\), their tensor product has all products \(\alpha_i\beta_j\); dimensions multiply. Symmetric and exterior powers retain specified symmetric or alternating combinations. Over the characteristic-zero fields used here, the rank-two tensor square splits into symmetric-square and exterior-square pieces.

<a id="dual"></a>

### Dual / contragredient

The space of linear measurements on a vector space, with the corresponding action induced by the original action. For an invertible representation matrix, the dual action has inverse eigenvalues. For complex unitary representations those inverse eigenvalues are complex conjugates, but inversion and conjugation are not the same operation in general.

<a id="isomorphism"></a>

### Isomorphism / equivalence

A reversible map preserving the relevant structure. Objects can have different coordinate descriptions yet be isomorphic. “Equivalent” depends on what information is being retained: almost-all-place matching, conjugate representations, and isomorphic geometric objects are different relations until a theorem connects them.

<a id="hilbert-space"></a>

### Inner product / Hilbert space / unitary

An inner product measures lengths and angles in a linear space. A Hilbert space is complete for the resulting distance, allowing infinitely many directions. A unitary operation preserves that inner product. Its finite-dimensional eigenvalues have magnitude 1; a matrix with normalized unit-circle eigenvalues need not itself be unitary in its current coordinate inner product.

<a id="compact"></a>

### Compact

A precise topological finiteness condition: every open cover has a finite subcover. In finite-dimensional real or complex Euclidean space, closed and bounded sets are compact. Compact groups can still contain infinitely many points; the circle is an example. The Euclidean shortcut does not apply unchanged to every infinite-dimensional space.

<a id="analysis-probability"></a>

## Functions, probability, and transforms

[Related videos](media/video_library.md#probability-gaussian) · [Back to index](#alphabetical-index)

<a id="complex-number"></a>

### Complex number / complex plane

A value \(a+bi\), where \(i^2=-1\), represented by a point in a plane. Its real part is \(a\), imaginary part is \(b\), and magnitude is \(\sqrt{a^2+b^2}\). Complex conjugation sends \(a+bi\) to \(a-bi\). This is the input/output setting of the L-functions here.

<a id="function-operator"></a>

### Function / operator

A function assigns one output to each allowed input. An operator is a function whose inputs and outputs are themselves vectors, functions, or structured objects; the operators used for spectral questions are usually linear with a specified domain. An eigenvalue describes an operator's action, not merely the name of a numerical dataset.

<a id="analytic"></a>

### Analytic / holomorphic / entire

A complex function is holomorphic when it is complex-differentiable in a neighborhood of every point of its domain; locally it has a convergent power-series description. Entire means holomorphic on the whole complex plane. These conditions are much stronger than continuity and make continuation highly constrained.

<a id="fourier-transform"></a>

### Fourier transform / spectral decomposition

A way to express a signal in oscillating components and measure their frequencies. More generally, a spectral decomposition organizes a space using modes adapted to its operators. This motivates the Hecke-eigenform viewpoint, while the arithmetic operators and their spaces need additional definitions.

<a id="laplace-mellin"></a>

### Laplace / Mellin transform

Transforms replace a function by integrals against special test patterns. Laplace uses exponential patterns; Mellin uses multiplicative power patterns and is natural for scaling. They help turn growth and prime-sum inequalities into analytic statements. Knowing the ordinary transform does not supply the repository's specialized residue argument.

<a id="laplacian"></a>

### Laplacian / Laplace eigenvalue / Maass form

The Laplacian is a differential operator measuring spatial variation. A Laplace eigenfunction is multiplied by a scalar when that operator is applied. A Maass form is an automorphic function with appropriate conditions, including a specified Laplace eigenvalue. That eigenvalue is distinct from its prime-indexed Hecke eigenvalues.

<a id="measure-distribution"></a>

### Measure / probability distribution

A measure consistently assigns nonnegative sizes to sets. It is a probability measure when the total size is 1. A distribution describes where a random quantity's values lie; a density is one possible way to describe it. Not every distribution has an ordinary density.

<a id="gaussian"></a>

### Gaussian / normal distribution

The familiar bell-shaped probability law, specified by a mean and variance. Independent Gaussian quantities remain Gaussian when added with fixed coefficients. A different use of “Gaussian” in the repository names the field \(\mathbb Q(i)\); it is not a probability distribution.

<a id="moments"></a>

### Mean / variance / covariance

The mean is an average; variance measures squared spread around that average; covariance measures a joint linear tendency of two quantities to move together. For jointly Gaussian quantities, zero covariance implies independence. That implication fails for general distributions.

<a id="independence"></a>

### Independence

For random quantities, knowing one does not change the other's probability law; joint probabilities factor in the appropriate sense. For vectors, linear independence instead means none is a redundant linear combination of the others. Independent sites in the repository have their own structural definition and tensor laws.

<a id="entropy"></a>

### Entropy / conditional entropy / mutual information

Entropy measures expected surprise in an observation: for discrete outcomes with probabilities \(p_i\), \(-\sum p_i\log p_i\). Conditional entropy measures remaining uncertainty after another observation. Mutual information measures uncertainty removed by observing the other quantity. Log base sets the units; entropy is not simply another name for the repository's rank.

<a id="central-limit"></a>

### Central limit theorem / convolution

A central-limit theorem explains why normalized sums of many independent contributions approach a Gaussian under its conditions. Convolution is the operation combining distributions of independent sums. A Sato–Tate distribution is a different arithmetic law, not a direct instance of every such sum becoming Gaussian.

<a id="haar-measure"></a>

### Haar measure / equidistribution

Haar measure is a translation-invariant way to measure a locally compact group; for a compact group it can be normalized to total mass 1. Equidistribution says observations eventually match the averages prescribed by a specified measure. It does not mean uniform in whichever coordinate or angle was drawn.

<a id="ranked-constructions"></a>

## The repository’s ranked and Gaussian constructions

[Related videos](media/video_library.md#rank-flags) · [Back to index](#alphabetical-index)

<a id="lin-world"></a>

### Lin / World

**Repository-specific structure names.** `Lin` starts from an additive group with selected subobjects of finite powers and laws for matrix-defined maps. `World` adds the specified rank, sites, tensors, completeness, and degree/height infrastructure. Read these as structured mathematical environments, not synonyms for an ordinary Python array or vector space.

<a id="flag-filtration"></a>

### Flag / filtration

A nested family of subspaces or subobjects indexed by a threshold. In the repository's flag law, rank at threshold \(t\) equals the measure of values at least \(t\). When total rank is 1 this behaves like a probability tail. Classical finite flags are a related, more familiar nested-subspace picture.

<a id="site-reading"></a>

### Site / reading / charged bit

**Here, repository vocabulary.** Sites organize support and independence. A reading is a finite observation that cannot distinguish records within the same partition class. Charged-bit structures attach measurements satisfying covariance, site, and transformation laws. “Charge” is not an assertion of physical electric charge, and “site” here is not a website or automatically a Grothendieck site.

<a id="height"></a>

### Height

An arithmetic size measure, analogous to bit length. For a reduced rational \(u/v\), logarithmic height is \(\log\max(|u|,|v|)\). In the ranked construction height is also a precisely specified structural quantity. It is not computer runtime, and different arithmetic normalizations must be tracked.

<a id="degree-slope"></a>

### Degree / slope

Degree has several meanings: polynomial power, field-extension dimension, L-function rank, or a geometric measurement of a bundle/divisor. In the ranked framework the specified degree uses volume minus height; slope is degree divided by rank. A slope distribution records slopes of the appropriate pieces, not simply slopes of lines on a plot.

<a id="h0-h1"></a>

### H⁰ / H¹

In ordinary sheaf cohomology, these name groups or vector spaces in degrees zero and one; H⁰ is the space of global sections. In part of this repository, quantities first called H⁰/H¹ are variational slope formulas. A realization theorem then constructs compatible section objects with the prescribed ranks. Do not assume their interpretation before that theorem.

<a id="flow"></a>

### Flow / logarithmic position

A flow expresses compatible continuous evolution. The repository uses a group with a real position map and compact phase directions; positions add under multiplication. Prime labels have position \(\log p\), turning multiplication by a prime into a shift in logarithmic scale. This is richer than just exponentiating one finite matrix.

<a id="theta-code"></a>

### Theta family / arithmetic code

**Repository-specific data:** a sufficiently regular family of subspaces with height bounds, arithmetic labels, and prime congruence/shift rules. It is not automatically a classical theta series, an error-correcting code, or software source code. Its exact compatibility laws make the later geometric constructions possible.

<a id="kernel-profile"></a>

### Profile / kernel / bump

A profile is a permitted test shape, often a nonnegative compactly supported function. Its associated kernel encodes constraints in a ranked object; total profile mass enters a rank-budget formula. A bump is a localized test function. These are mathematical test objects, not performance benchmarks or ordinary matrix kernels without further identification.

<a id="limit-ultralimit"></a>

### Limit / ultralimit

A limit is a value or object approached in a specified sense. An ultralimit uses a rule selecting coherent “large” sets of stages to build a limiting object, even when ordinary convergence is unavailable. The repository combines this with rescaling and structural compatibility. It need not yield a finite executable construction.

<a id="conservative-realization"></a>

### Conservative extension / realization

A conservative extension enlarges an ambient mathematical setting while preserving the properties specified by the construction. A realization turns abstract predicted data into an actual object carrying them—for example, an H⁰ value into a section-space rank. Which properties survive is supplied by the theorem, not the everyday word “conservative.”

<a id="hodge-sign"></a>

### Hodge sign / intersection bound / Bézout budget

Geometric pairings can be forced to have particular signs or size bounds. Classical Bézout bounds intersections in terms of degrees under the relevant conditions; here analogous height/rank budgets control crossing constraints. The repository's generalized Hodge-sign and crossing machinery must be defined separately from the classical motivating theorems.

<a id="geometry"></a>

## Geometry, local data, and global shape

[Related videos](media/video_library.md#blowups-schemes) · [Back to index](#alphabetical-index)

<a id="variety"></a>

### Variety

A geometric object described by polynomial equations, possibly in several coordinate charts and over different fields. The equation \(x^2+y^2=1\) is an elementary model. Depending on convention, “variety” may require a single irreducible piece, so exact source definitions matter.

<a id="scheme"></a>

### Scheme

A flexible algebraic-geometric object formed by gluing spaces built from rings. It retains arithmetic and infinitesimal information that a bare set of solutions misses. The scheme of the integers places different prime characteristics in one geometric object. It uses local coordinate rings rather than one fixed real picture.

<a id="spectrum-of-ring"></a>

### Spectrum of a ring: Spec(R)

An algebraic-geometric space whose points are prime ideals of a ring, with additional local algebraic data making it an affine scheme. It is a different meaning of “spectrum” from operator eigenvalues. Seeing `Spec` in a scheme formula does not by itself refer to a Fourier or Frobenius spectrum.

<a id="curve-genus"></a>

### Curve / genus

An algebraic curve has one algebraic dimension; a smooth complex curve has two real dimensions and can look like a surface. For a smooth compact complex curve, genus counts handles: a sphere has genus 0 and a torus genus 1. Algebraic definitions extend this invariant beyond complex pictures. Generalized “curves” in the repository require their own structure.

<a id="elliptic-curve"></a>

### Elliptic curve

A smooth projective genus-one curve with a chosen point, giving its points an algebraically defined addition law. It is not a geometric ellipse. Equations such as \(y^2=x^3-x+1\), together with the point at infinity, give examples when nonsingular. Over finite fields its point count supplies the running arithmetic fingerprint.

<a id="smooth-singular"></a>

### Smooth / singular

Smooth geometry has well-behaved local coordinates, without an algebraic crossing or cusp defect. A singular point lacks that regularity. The origin of \(y^2=x^3\) is a cusp, although most points of that curve are smooth. Exact algebraic smoothness works over fields where a drawn real picture is insufficient.

<a id="sheaf"></a>

### Sheaf

A rule for permitted data on each open region, restriction to smaller regions, and unique gluing when local data agree on overlaps. Compatible regional datasets provide an analogy. A sheaf contains these operations and laws, not merely a bag of values collected from a space.

<a id="section"></a>

### Section

For a sheaf or bundle, a choice of permitted data over a region; a global section works over the entire space. For a projection of groups, a section is instead a compatible map choosing a lift of every base element and splitting the projection. Both are “sections,” but their data types differ.

<a id="cohomology"></a>

### Cohomology

Linear/algebraic measurements of global geometry, organized by degrees. They can capture holes, sections, and gluing obstructions, depending on the theory. Étale cohomology uses algebraic covering information and carries arithmetic symmetries; de Rham cohomology uses differential forms. Comparison theorems relate different measurements in an appropriate setting.

<a id="differential-form"></a>

### Differential form

A geometric or algebraic object that can be integrated along paths or higher-dimensional cycles; a one-form looks locally like sums of \(f_i(x)\,dx_i\). Differential forms provide coordinate-compatible ways to measure geometry and define periods and de Rham cohomology.

<a id="divisor"></a>

### Divisor

A formal integer-weighted collection of suitable geometric loci. On a curve it is a finite weighted list of points. Zeros and poles of a rational function give a divisor, with their multiplicities and signs. It does not mean an ordinary integer divisor in this use.

<a id="riemann-roch"></a>

### Riemann–Roch

A theorem relating how many independent functions/sections exist with specified allowances for poles to degree, genus, and a dual obstruction. It makes section-counting systematic. The repository's generalized version has ranked variational quantities and a realization step; the classical theorem motivates rather than defines that full construction.

<a id="cover"></a>

### Cover / covering space

A map locally resembling several separate sheets of the same region; \(z\mapsto z^3\) on the punctured complex plane has three sheets. An **open cover**, a collection of regions whose union is the whole space, is another meaning. The generalized arithmetic covers in the source carry additional structure.

<a id="etale"></a>

### Étale

An algebraic condition modeling a locally well-behaved coordinate change. A finite étale map is the counterpart of an unbranched finite-sheeted cover. Over the complex numbers, \(z\mapsto z^3\) is étale away from zero; adding zero introduces a branch point. The algebraic definition also works outside complex geometry.

<a id="fundamental-group"></a>

### Fundamental group / profinite / pro-p

Topologically, the fundamental group combines loops from a basepoint, identifying continuously deformable loops. The étale fundamental group records compatible symmetries of finite étale covers. **Profinite** means built as an inverse limit of finite groups; **pro-p** restricts to finite p-groups. Arithmetic fundamental groups also encode field symmetries.

<a id="monodromy"></a>

### Monodromy

The transformation obtained by transporting data around a closed loop. Continuing a square root once around zero changes its sign. A vector of differential-equation solutions can return multiplied by a matrix. Finite monodromy means only finitely many transformations occur, not that there are finitely many loops.

<a id="connection"></a>

### Connection / horizontal solution

A rule for differentiating vector-valued data while accounting for changing local frames. A horizontal solution has zero connection-derivative; in coordinates this can be a system \(y'=A(x)y\). Its analytic continuation can produce monodromy.

<a id="p-curvature"></a>

### p-curvature

After reduction modulo \(p\), compare applying a connection-derivative \(p\) times with the connection along the p-th power of the underlying derivative. Their discrepancy is p-curvature. It is an arithmetic characteristic-p measurement, not ordinary curvature of a surface. Vanishing at several sampled primes is weaker than vanishing for every sufficiently large prime.

<a id="projective-proper"></a>

### Projective / proper

Projective geometry includes directions at infinity in an algebraic framework. Properness generalizes a compactness-like condition in algebraic geometry; over the complex numbers a proper variety has compact complex points. These are precise geometric conditions, not judgments that an argument or construction is “proper” in ordinary language.

<a id="blowup-resolution"></a>

### Blowup / resolution of singularities

A blowup replaces a locus by directional information, sometimes separating behavior compressed into a singular point. For \(y^2=x^3\), the chart \(y=ux\) gives strict transform \(u^2=x\). A resolution uses controlled modifications to obtain smooth geometry; the full source theorem additionally controls exceptional loci and compatibility.

<a id="flattening-compactification"></a>

### Flattening / compactification

Flattening modifies a family so its algebraic fibers vary in a controlled way. The flatness condition means the relevant tensor operation preserves exact relations; “flat” is not a visual absence of curvature. Compactification places an object inside a suitable complete/proper geometric object, adding controlled boundary data. These support global constructions and base-change arguments.

<a id="moduli-lattice"></a>

### Moduli space / lattice

A moduli space parametrizes geometric objects together with specified equivalences and extra structure. An ordinary period lattice is a discrete collection of integer combinations of basis periods. An **order lattice** of subobjects instead refers to meet/intersection and join/span operations; those two meanings of lattice must be distinguished.

<a id="langlands-motives"></a>

## Automorphy, motives, and geometric recognition

[Related videos](media/video_library.md#tensor-functoriality) · [Back to index](#alphabetical-index)

<a id="automorphic-form"></a>

### Automorphic form / representation

An automorphic form is a function on a group-shaped arithmetic space obeying specified symmetry, regularity, and growth conditions. An automorphic representation is an irreducible representation occurring in the group action on an appropriate space of automorphic functions, possibly through a quotient. Classical modular forms are important low-rank examples; general adelic versions are more structured than arbitrary periodic signals.

<a id="automorphic-spectrum"></a>

### Automorphic spectrum

The representations occurring when an appropriate automorphic function space is decomposed, with multiplicities and sometimes continuous families. A chosen eigenform's prime-indexed Hecke data is a more specific object. Thus the spectrum of all such forms is not simply the two Frobenius roots at one prime.

<a id="cusp-form"></a>

### Cusp form / cuspidal / unipotent

A cusp form has vanishing specified averages over unipotent directions, removing certain boundary contributions. Unipotent triangular matrices with diagonal entries 1 behave like shear operations. Cuspidality selects an important discrete part of the automorphic spectrum; the exact average-vanishing conditions are more precise than an informal picture of decay near a cusp.

<a id="hecke-eigenform"></a>

### Hecke operator / eigenform

A Hecke operator is an arithmetic averaging/correspondence operation on functions. A simultaneous eigenform is changed only by a scalar under each relevant operator. At an unramified place the Hecke algebra is commutative, enabling joint spectral data. The Fourier analogy motivates this viewpoint but does not define these arithmetic operators.

<a id="satake-parameters"></a>

### Satake parameters

An unordered multiset packaging an unramified place's Hecke eigenvalues in a standard polynomial form. A rank-two Hecke trace can be the sum of two parameters, so the trace and the pair of roots are not literally the same list. Matching with Frobenius roots requires the prescribed normalization.

<a id="langlands-reciprocity"></a>

### Langlands correspondence / reciprocity

Precise dictionaries connecting arithmetic matrix symmetries with automorphic spectral data, usually through local parameters. This guide accepts the repository's stated results. Existence, uniqueness, local compatibility, weights, and irreducibility/cuspidality are distinct parts of the corresponding theorem, not consequences of the word “dictionary.”

<a id="functoriality"></a>

### Functoriality

Operations on the shared representation data have matching automorphic constructions. Tensoring multiplies local eigenvalues pairwise; symmetric powers and field changes have their own rules. A lift can split into an isobaric sum of constituents rather than one cusp form. This is more specific than saying every mathematical function preserves every structure.

<a id="base-change-induction"></a>

### Base change / induction

Base change moves an object to a larger field; representation restriction is the corresponding direction on Galois groups. At an unramified residue degree \(f\), eigenvalues become \(\alpha_i^f\). Induction builds a representation over the smaller field from one over an extension and generally multiplies dimension by the extension degree.

<a id="isobaric-multiplicity"></a>

### Isobaric sum / multiplicity one

An isobaric sum packages automorphic constituents in the analogue of a semisimple direct sum; it need not be one cuspidal object. Multiplicity-one results give uniqueness or occurrence bounds in a specified setting. They can make almost-all local fingerprints determine the global object, but only under their stated conditions.

<a id="ramanujan-tempered"></a>

### Ramanujan / tempered

Temperedness is a technical representation-theoretic bound on spectral growth. In the relevant unramified unitary GL_n setting it says normalized Satake parameters have magnitude 1. Ramanujan-type statements assert the required temperedness. For a weight-one rank-two example this corresponds to a trace bound of size \(2\sqrt p\), not every raw trace being at most 1.

<a id="selberg"></a>

### Selberg bound

A lower bound on the relevant nontrivial Laplace eigenvalues in the specified congruence setting, often written \(\lambda\ge1/4\). Constant functions can have eigenvalue zero and are not the nontrivial cuspidal spectrum at issue. Preserve the precise space, level, and form hypotheses.

<a id="sato-tate"></a>

### Sato–Tate

A law describing how normalized prime fingerprints are distributed using Haar measure on an associated compact group. The familiar SU(2) trace law is semicircular on \([-2,2]\), but other objects can have other groups and distributions. It controls statistics across primes, rather than only a bound at one prime.

<a id="arthur"></a>

### Arthur parameters

Additional structured representation data used to describe automorphic spectra for broader groups and their constituents. In this guide they occur in the split-reductive extension beyond the basic GL_n picture. Their stated form should not be paraphrased as every automorphic representation of every group being tempered.

<a id="artin-geometric"></a>

### Artin / geometric Galois representation

An Artin representation is a continuous Galois representation with finite image. In the Fontaine–Mazur discussion, a geometric p-adic representation instead satisfies continuity, finite ramification, and the required de Rham conditions, with irreducibility added where stated. Its image can be infinite. “Geometric” here can be a recognition condition before an actual geometric source is constructed.

<a id="fontaine-mazur"></a>

### Fontaine–Mazur

The family of questions linking suitable arithmetic p-adic representations to geometric origins and, in the guide's formulations, automorphy. The exact continuity, irreducibility, ramification, Hodge, and twist hypotheses matter. It is not a label asserting arbitrary continuous matrix actions come from varieties.

<a id="period-hodge"></a>

### Period / period lattice / Hodge structure

A period is an integral of a differential form over a suitable path or cycle. For an elliptic curve, independent complex periods generate a lattice, giving the analytic picture \(\mathbb C/\Lambda\). A Hodge structure packages how cohomology separates by differential-form type, together with rational/integral compatibility. Generalized Hodge-sign structures in the repository need additional definitions.

<a id="abelian-variety"></a>

### Abelian variety / Jacobian

An abelian variety is a smooth projective algebraic variety with a commutative algebraic addition law; elliptic curves are its one-dimensional examples. A curve's Jacobian is an abelian variety organizing its degree-zero divisors modulo functions' zeros and poles. A genus-g curve has a g-dimensional Jacobian.

<a id="isogeny"></a>

### Isogeny

A surjective algebraic group map between abelian varieties with finite kernel. Multiplication by a nonzero integer \(n\) on a complex elliptic curve is an example, with \(n^2\) points in its kernel. Isogenous objects need not be isomorphic, even though they share substantial arithmetic structure.

<a id="tate-module"></a>

### Tate module / torsion

A torsion point becomes zero after adding it to itself a specified number of times. A Tate module assembles compatible \(\ell^n\)-torsion points for every \(n\), carrying Galois actions. For a characteristic-zero elliptic curve it has rank 2 over \(\mathbb Z_\ell\), and dimension 2 after passing to \(\mathbb Q_\ell\). It is not one finite torsion set.

<a id="period-ring"></a>

### Period ring / de Rham / crystalline / semistable

Period rings are comparison environments relating p-adic Galois actions to filtered linear/differential data. A de Rham representation has enough invariants in the de Rham environment to recover its dimension. Crystalline and semistable are further local conditions with Frobenius/monodromy structure. These are strong arithmetic properties, not synonyms for continuity or an ordinary smooth graph.

<a id="weight-purity"></a>

### Weight / purity / Tate twist

Pure weight \(w\) means good-prime algebraic eigenvalues and all their algebraic conjugates, viewed through complex embeddings, have magnitude \(q^{w/2}\). A Tate twist multiplies by a specified power of a one-dimensional cyclotomic representation, shifting weights. Signs depend on conventions. Weight is a scale law, not vector-space dimension.

<a id="compatible-system"></a>

### Compatible system

Representations over different \(\ell\)-adic coefficient fields whose good-prime characteristic polynomials agree through one specified common coefficient field. Their matrices need not belong to the same field or have the same entries. Independence of \(\ell\) is expressed through this shared arithmetic data.

<a id="motive"></a>

### Motive / realization

A motive packages arithmetic geometry behind different cohomology measurements. A realization gives one of its linear-algebraic views, such as de Rham or étale data. There are several precise categories of motives; the word does not identify one universal implementation. The source also uses concrete systems and reconstruction machinery before its later motive-category constructions.

<a id="shtuka"></a>

### Shtuka

Conventionally, geometric data with a controlled modification and comparison involving Frobenius. It mediates arithmetic and representation-theoretic constructions. The repository has generalized definitions in terms of ranked lattices, scale changes, and profile kernels. Classical shtuka lectures give background; the source definition specifies the actual object here.

<a id="anabelian-section"></a>

### Anabelian geometry / section conjecture

Anabelian geometry asks how rich noncommutative arithmetic covering symmetries determine geometry. The section conjecture relates rational points to compatible splittings of an arithmetic fundamental-group projection, with conjugacy and curve hypotheses. The guide's number-field result concerns smooth proper geometrically connected curves of genus at least 2, not arbitrary spaces.

<a id="mumford-tate"></a>

### Mumford–Tate

The group packaging rational algebraic symmetries compatible with a Hodge structure. Comparison questions ask how these complex-geometric symmetries relate to p-adic Galois symmetries. The term names a specific structure and comparison problem, not every symmetry visible in any chosen period matrix.

<a id="deformation-patching"></a>

### Deformation / patching / potential automorphy

Deformation studies families of representations satisfying prescribed equations and local conditions. Patching assembles coherent level/quotient data into a global algebraic object supporting automorphic information. Potential automorphy first proves automorphy after a field extension, then suitable descent can return to the original field. These are exact structural constructions, not numerical regression on finite samples.

<a id="bounds-and-proofs"></a>

## Finiteness, notation, and proof language

[Related videos](media/video_library.md#lean-proofs) · [Back to index](#alphabetical-index)

<a id="radical-abc"></a>

### Radical / abc

The radical multiplies distinct prime factors once: \(\operatorname{rad}(72)=6\). The abc inequality bounds a coprime sum \(a+b=c\) using \(\operatorname{rad}(abc)^{1+\varepsilon}\) times a constant depending on \(\varepsilon\). That constant is essential; it does not say every triple has size below its radical.

<a id="discriminant"></a>

### Discriminant

A numerical invariant with several related uses. For a polynomial or elliptic model, its vanishing signals repeated-root/singular behavior; prime divisors often identify exceptional reduction. A number-field discriminant records arithmetic complexity and ramification. The intended object and normalization determine the precise meaning.

<a id="special-defect"></a>

### Special locus / defect / atypical intersection

A special locus has specified extra algebraic relations or symmetry. Defect is the dimension of the smallest special container minus the object's dimension. An intersection is atypical when it is larger than the expected dimension count. “Special” and “defect” are technical notions here, not merely rare events or software bugs.

<a id="zilber-pink"></a>

### Zilber–Pink

A framework for finiteness of unexpectedly large intersections with special loci, including torus, modular, and Shimura settings. The root-of-unity points on \(x+y=1\) provide the guide's small example. General finiteness and effective bounds have their own precise ambient definitions and hypotheses.

<a id="effective"></a>

### Effective / computable / feasible

Effective means the result supplies a sufficiently explicit or computable bound/construction in the stated sense. Feasible means it can be carried out with practical resources. An Ackermann-sized bound can be mathematically explicit and prohibitively large. Existence, uniqueness, computability, and a fast algorithm are separate conclusions.

<a id="category-functor"></a>

### Category / functor

A category organizes objects and structure-preserving maps with composable identities. A functor transports that organization while preserving identities and composition. This language expresses compatible constructions across kinds of geometry or representations. It does not mean an arbitrary data conversion automatically respects all mathematical operations.

<a id="hypothesis-theorem"></a>

### Hypothesis / definition / theorem / corollary

A definition specifies what a term means; a hypothesis is an assumption; a theorem supplies a proved implication or conclusion; a corollary follows from other results. Defining a proposition is not proving it. An intermediate theorem can take a hypothesis that a later assembly supplies internally.

<a id="lean-prop"></a>

### Lean / Prop / proof object

Lean is the formal language/proof assistant used by the repository. `Prop` is its sort of propositions, and a term of a proposition's type is a proof. A structure packages fields and laws; typeclass assumptions such as `[Field F]` supply required mathematical structure. The guide explains the public proof contracts before tracing their implementation.

<a id="noncomputable"></a>

### Noncomputable

A Lean declaration may use mathematical choices without providing an extracted executable algorithm. It can still be a precise mathematical definition or proof. The label does not mean “incorrect,” nor does a proof of existence automatically give a practical Python constructor.

<a id="worked-bridge"></a>

## Worked bridge: points → spectrum → local factor → L-function

This is the same example as the main guide, unpacked one data type at a time.

1. **An equation:** \(E:y^2=x^3-x+1\).
2. **One finite arithmetic environment:** reduce modulo the good prime 5 and count 8 projective points, including the point at infinity.
3. **One summary number:** \(a_5=5+1-8=-2\).
4. **The Frobenius characteristic polynomial:** \(P_5(X)=X^2-a_5X+5=X^2+2X+5\).
5. **Its roots:** \(-1+2i,-1-2i\). These are the associated local Frobenius eigenvalues in this convention. Their sum is −2, product is 5, and magnitude is \(\sqrt5\).
6. **A local denominator:** \(Q_5(t)=1-a_5t+5t^2=1+2t+5t^2\).
7. **The local factor:** \(L_5(s)=1/Q_5(5^{-s})\). At \(s=2\), it is \(125/136\approx0.919118\).
8. **The global arithmetic object:** combine the appropriate local factors over all primes, including the correct exceptional factors, in an initial convergence region. Further theorems provide continuation and the completed function's analytic properties.

The two polynomials play different roles:

\[
\underbrace{\det(XI-A_5)}_{\text{roots are eigenvalues}}
=X^2+2X+5,
\qquad
\underbrace{\det(I-tA_5)}_{\text{local-factor denominator}}
=1+2t+5t^2.
\]

The denominator's roots are reciprocals of the nonzero eigenvalues, not the same roots. A zero of the **global L-function** is instead a complex input where its continued output vanishes. It is not one of the local matrix eigenvalues, and setting a local denominator to zero produces a local pole rather than a global zero.

```python
alpha = complex(-1, 2)
beta = alpha.conjugate()
assert alpha + beta == -2
assert alpha * beta == 5
t = 5 ** -2
denominator = (1 - alpha*t) * (1 - beta*t)
local_value = (1 / denominator).real
assert abs(local_value - 125/136) < 1e-12
```

For unitary normalization divide both eigenvalues by \(\sqrt5\). More generally, for pure weight \(w\),

\[
L^{\mathrm{unitary}}(s)=L^{\mathrm{arithmetic}}(s+w/2)
\]

with matching local/archimedean conventions. Weight one shifts arithmetic center 1 to unitary center 1/2.

## Words that should not be silently interchanged

| Similar-looking words | Difference |
|---|---|
| Spectrum; characteristic polynomial | The polynomial encodes a finite matrix's eigenvalues; they are different data types |
| Local eigenvalue; Hecke trace; L-function zero | A matrix root, a scalar arithmetic eigenvalue/trace, and a complex input of a global function |
| Continuous time; continuous spectrum | Smoothly varying evolution versus a type of spectral behavior |
| Spectrum; Spec(R) | Operator/representation data versus a geometric prime-ideal space |
| Rank; dimension; entropy; weight | Independent-output size, basis count, information uncertainty, and arithmetic scaling law |
| Gaussian probability; Gaussian field | A normal distribution versus the field Q(i) |
| Sheaf section; section of a group projection | Compatible geometric data versus a compatible splitting/lift map |
| Classical curve/shtuka; generalized source structure | A familiar motivating object versus a precisely defined additional construction |
| Finite image; finite ramification | Finitely many action matrices versus only finitely many exceptional primes |
| Existence; effective bound; fast algorithm | Three different levels of computational access |

## Where to go for exact definitions

The [source map](source_map.md) and [detailed notes](detailed_notes.md) trace the authoritative declarations. Useful compact entry points include:

- [Elementary mathematical contracts and Euler factors](../Results/Clauses/Defs/Statement.lean).
- [Cusp forms and Satake relations](../GaussianModel/Ramanujan/Statement.lean).
- [All-rank eigenform/local-factor interface](../GaussianModel/AllRanks/Statement.lean).
- [Purity, weights, and compatible systems](../Motives/Weights/Statement.lean).
- [Two-way reciprocity contract](../Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean).
- [Flags as probability laws](../GaussianModel/Foundations/Flag/Defs.lean).
- [Generalized section and shtuka structures](../Results/Clauses/Defs/Shtuka.lean).
- [p-curvature recurrence](../PCurvature/Statement/Curvature.lean).

For conventional background definitions, see the [LMFDB L-function entry](https://www.lmfdb.org/knowledge/show/lfunction), [3Blue1Brown's eigenvalue lesson](https://www.3blue1brown.com/lessons/eigenvalues/), and [MIT's operator-spectrum lecture](https://ocw.mit.edu/courses/18-102-introduction-to-functional-analysis-spring-2021/resources/18102-sp21-lecture-20/). The [video library](media/video_library.md) supplies the broader learning path.
