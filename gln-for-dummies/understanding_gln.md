# Understanding gln: arithmetic, spectra, and reconstructed geometry

**New to all of this? Read [gln in one page](start_here.md) first.**

[listen](./Podcast_understanding_gln.md.mp3) (generated with [docent-chrome-plugin](https://github.com/yepher/docent_chrome_plugin)

This doc is designed to be viewed with [yelk](yelk-0.1.16-beta.3.zip)

This guide takes the repository's mathematics as accurate, as requested. Its purpose is to explain the objects, the connections, and what the stated results make possible. It is a source-grounded learning guide, not an independent proof audit.

The central idea is that an arithmetic object can have several very different descriptions: equations, symmetries represented by matrices, a family of polynomials indexed by primes, and an [automorphic spectrum](terminology.md#automorphic-spectrum). The repository builds bridges between those descriptions and uses geometric signs, ranks, and intersection bounds to control the [associated spectra](terminology.md#associated-spectra) and [L-functions](terminology.md#l-function).

For a software engineer, the most useful initial analogy is **multiple implementations sharing a carefully specified mathematical interface**. At a good prime, that interface is usually a [characteristic polynomial](terminology.md#characteristic-polynomial). The analogy helps organize the material; it is not a claim that the theory supplies an efficient compiler between all its objects.

## How to use this guide

Start with [What makes GLₙ special?](https://youtu.be/kdQEZrHbiQc), a 2½-minute animated overview of the repository’s scope and distinctive approach.

Read Chapters 1–5 first. They develop the shared arithmetic/spectral interface through small computations. Chapters 6–9 explain the repository's distinctive [Gaussian](terminology.md#gaussian), ranked, code, and geometric constructions. Chapters 10–13 connect the other large branches. Chapter 14 explains how to read the Lean. The final chapters distinguish implications, algorithms, and interpretations.

New to the vocabulary? Use the [plain-language terminology guide](terminology.md), starting with [associated spectra](terminology.md#associated-spectra), [L-functions](terminology.md#l-function), and the [point-count-to-L-factor example](terminology.md#worked-bridge).

Companions in this folder:

- [Terminology and notation](terminology.md): plain-language definitions, examples, and distinctions between overloaded words.
- [YouTube video companions](media/video_library.md): concept-by-concept background, with 3Blue1Brown preferred where available.
- [Source map and reading route](source_map.md): every major branch and selected source entry points.
- [Runnable Python examples](examples.py): standard library only; run `python3 examples.py`.
- [Notebook version](examples.ipynb): staged versions of the same examples.
- [Numerical data](experiments.json) and [figure renderer](make_figures.py).
- [Interactive Frobenius visualization](frobenius-scales.html).
- [Detailed source notes](detailed_notes.md): more definitions, hypotheses, and proof-file anchors.
- [Repository inventory](repository_inventory.json) and compressed [source catalogue](source_catalogue.csv.gz).

### Evidence labels

**Background** means conventional mathematical vocabulary used to explain the source. **Repository result** means a statement supplied by the repository's theorem/assembly files, under its definitions and hypotheses. **Interpretation** means my explanatory synthesis or analogy. **Deduction** means a consequence I draw, accepting the relevant repository results. **Teaching example** means a new finite computation created for this guide, not code found in the repository.

The guide surveyed the complete source tree and machine-scanned all 129,497 Lean files, totaling 18,202,147 lines, for imports, declarations, and computational commands. It closely reads selected definitions, statements, proofs, and assemblies throughout all major branches. It does not claim that every one of the 18.2 million proof lines was individually read. There is one short README and no Python scripts, notebooks, or `#eval` demonstrations in the original tree. `Results.All` reaches every local implementation module; the only Lean file outside that closure is `Challenge.lean`, the compact specification. No Lean build was run. The original files were left unchanged.

![Conceptual map](figures/concept-map.png)

This is a teaching map. Its arrows summarize many theorems with hypotheses, rather than the literal import graph.

## 1. Begin with equations observed at different primes

### One equation, many arithmetic environments

> **Video companion — optional undergraduate prerequisites:** [Galois theory: Finite fields](https://www.youtube.com/watch?v=c6FlpordfDk) (Richard E Borcherds); [Galois theory: Field extensions](https://www.youtube.com/watch?v=HpzVD1l3Olw) (Richard E Borcherds). [More videos for this concept](media/video_library.md#arithmetic-galois).

**Background.** A polynomial with integer coefficients can be evaluated over the integers, rationals, reals, complex numbers, or a [finite field](terminology.md#finite-residue-field). Reducing modulo a prime changes the environment while preserving addition and multiplication.

For example, over the field $\mathbb F_5=\lbrace 0,1,2,3,4\rbrace $, arithmetic wraps modulo 5. The nonzero elements have inverses: $2\cdot3=1\pmod5$. Prime moduli matter because this field property can fail for composite moduli.

Consider $f(x)=x^3-2$. A tiny program measures its roots in several environments:

```python
for p in (5, 7, 31):
    roots = [x for x in range(p) if (x**3 - 2) % p == 0]
    print(p, roots)
# 5  [3]
# 7  []
# 31 [4, 7, 20]
```

The equation is fixed, but its behavior changes with the prime. Number theory asks how these observations fit together and what global structure explains them.

For a [number field](terminology.md#number-field) $F$, a finite extension of $\mathbb Q$, the appropriate observations occur at [prime ideals](terminology.md#prime-ideal) $v$ of its ring of integers. The [residue field](terminology.md#finite-residue-field) has size $q_v=p^f$, potentially a prime power. Throughout the guide, formulas written with $p$ over $\mathbb Q$ generalize using $q_v$.

### A richer example: counting an elliptic curve

> **Video companion — accessible university overviews:** [Open Days 2019 Part 2: Pure Mathematics at Oxford](https://www.youtube.com/watch?v=P8bm8B1KSc0) (Oxford Mathematics); [Elliptic curves](https://www.youtube.com/watch?v=6eZQu120A80) (Imperial College London). [More videos for this concept](media/video_library.md#elliptic-frobenius).

**Teaching example.** Take

$$
E:\quad y^2=x^3-x+1.
$$

At good primes, its projective curve includes one point at infinity. Its discriminant is $-368=-16\cdot23$, so we omit 2 and 23. Count solutions and define

$$
N_p=\lvert E(\mathbb F_p)\rvert,\qquad a_p=p+1-N_p.
$$

The runnable program computes:

| Prime $p$ | $N_p$ | $a_p$ | $a_p/\sqrt p$ |
|---:|---:|---:|---:|
| 3 | 7 | −3 | −1.732051 |
| 5 | 8 | −2 | −0.894427 |
| 7 | 12 | −4 | −1.511858 |
| 11 | 10 | 2 | 0.603023 |
| 13 | 19 | −5 | −1.386750 |
| 17 | 14 | 4 | 0.970143 |

Here is the counting core:

```python
from collections import Counter

def count_points(p):
    squares = Counter(y*y % p for y in range(p))
    return 1 + sum(squares[(x*x*x-x+1) % p] for x in range(p))

assert count_points(5) == 8
```

This is an ordinary finite computation. The advanced problem is to understand the entire sequence $(a_p)_p$, its structural origin, its distribution, and the analytic function it determines.

## 2. Symmetry compresses the arithmetic observations

### Galois groups and representations

> **Video companion — background:** [Group theory, abstraction, and the 196,883-dimensional monster](https://www.youtube.com/watch?v=mH0oCDa74tE) (3Blue1Brown); [Representation theory: Introduction](https://www.youtube.com/watch?v=Q9OsEZV5YX8) (Richard E Borcherds). [More videos for this concept](media/video_library.md#arithmetic-galois).

**Background.** A [Galois automorphism](terminology.md#galois-group) permutes algebraic numbers while preserving all arithmetic relations over a specified base field. The absolute Galois group $G_F=\mathop{\mathrm{Gal}}(\overline F/F)$ records these symmetries across every finite algebraic extension.

A [representation](terminology.md#representation) replaces a complicated symmetry by a matrix:

$$
\rho:G_F\longrightarrow\mathrm{GL}_n(K),\qquad
\rho(gh)=\rho(g)\rho(h).
$$

[Changing basis](terminology.md#change-of-basis) conjugates every matrix by the same invertible matrix. Traces, determinants, and characteristic polynomials remain unchanged. Those invariants are therefore better interchange data than individual matrix entries.

An **[irreducible](terminology.md#irreducible)** representation has no nonzero [proper](terminology.md#projective-proper) invariant subspace. A **[semisimple](terminology.md#semisimple)** one is a direct sum of irreducibles. Merely being indecomposable does not imply irreducibility.

An [Artin representation](terminology.md#artin-geometric) has finite image. An $\ell$-adic [geometric representation](terminology.md#artin-geometric) can have infinite image; continuity, ramification, and local [Hodge](terminology.md#period-hodge) conditions take over the finiteness role. Finite image, finite [inertia](terminology.md#inertia-ramification) image, and ramification at only finitely many primes are different properties.

### Frobenius is the canonical local observation

> **Video companion — undergraduate arithmetic background:** [Galois theory: Frobenius automorphism](https://www.youtube.com/watch?v=OeynencPfpg) (Richard E Borcherds). [More videos for this concept](media/video_library.md#elliptic-frobenius).

For a finite field of size $q$, the power map $x\mapsto x^q$ acts on its extensions and algebraic closure, fixing the base field itself. A [Frobenius element](terminology.md#frobenius) lifts the relevant residue symmetry into a Galois group. Its conjugacy class, rather than a distinguished matrix, is the natural datum.

**Inertia** measures symmetry invisible after passing to the residue field. At an [unramified](terminology.md#inertia-ramification) prime, inertia acts trivially, so the representation's Frobenius polynomial is independent of lift choices.

For the elliptic curve, one obtains a degree-two polynomial

$$
P_p(X)=X^2-a_pX+p.
$$

At $p=5$, it is $X^2+2X+5$, with roots

$$
\alpha_5=-1+2i,\qquad\beta_5=-1-2i.
$$

Their sum is −2 and product is 5. A representative matrix with this polynomial is

$$
A_5=\begin{pmatrix}0&-5\cr 1&-2\end{pmatrix}.
$$

This companion matrix represents one polynomial's linear algebra. Choosing it does not construct an entire compatible Galois representation across all primes.

### Why the degree-two fingerprint is powerful

> **Video companion — background:** [Eigenvectors and eigenvalues](https://www.youtube.com/watch?v=PFDu9oVAE-g) (3Blue1Brown). [More videos for this concept](media/video_library.md#linear-algebra).

Let $s_m=\alpha_p^m+\beta_p^m$. The characteristic polynomial gives

$$
s_0=2,\quad s_1=a_p,\quad s_m=a_ps_{m-1}-ps_{m-2}.
$$

The corresponding point counts over extension fields are

$$
\lvert E(\mathbb F_{p^m})\rvert=p^m+1-s_m.
$$

For $p=5$, the recurrence gives 8, 32, 104, 640, and 3,208 for degrees 1 through 5. The Python script derives these through the recurrence; it does not independently construct and enumerate those extension fields.

**Interpretation.** A small spectral interface controls infinitely many related observations, much as a finite transition matrix determines arbitrarily long state evolution. The compatibility of such interfaces across primes is the difficult arithmetic structure.

The repository's two-way reciprocity interface is particularly explicit in [AutomorphicToGalois/Statement.lean](../Reciprocity/AllWeights/GaloisRepresentations/AutomorphicToGalois/Statement.lean#L13). It includes geometric hypotheses, matching, existence, uniqueness, and local compatibility. Its Frobenius conventions can involve an inverse; the polynomial convention in this teaching example is fixed by the displayed point-count formula.

### What happens at the exceptional primes

**Worked example.** Return to $y^2=x^3-x+1$. Modulo 5 the curve is smooth, and counting 8 points gave $a_5=-2$. Modulo 23 the same cubic factors as $(x-13)^2(x-20)$. The repeated root makes $(13,0)$ a singular point. To see its shape, set $u=x-13$. The equation becomes $y^2=u^2(u+16)$, so the two tangent lines at the origin are $y=4u$ and $y=-4u$. Both slopes are visible on the 23-hour clock. This is a **split node**, a crossing with both branches defined modulo 23.

[![The curve y² = x³ − x + 1 modulo 23, drawn as 22 dots. A ring marks the node at (13, 0). The app labels it a split crossing with slopes 4 and −4.](figures/app/break-at-23.png)](https://github.com/yepher/MathProofBound)

*The same curve in [MathProofBound](https://github.com/yepher/MathProofBound), a companion Mac app. The ring marks the node at $(13,0)$.*

Counting all points on this singular model gives 23, including the node and the point at infinity. You can see the count by writing $t=y/(x-13)$ away from the node. Then $x=t^2+20$ and $y=t(x-13)$, so every value of $t$ gives a point, with $t=4$ and $t=-4$ giving the same node. That gives 22 affine points and one at infinity.

Write $T=p^{-s}$ and let $P_p(T)$ denote the denominator of the Euler factor in [Chapter 4](#4-l-functions-assemble-the-local-fingerprints). The two primes give:

| Prime | Shape modulo the prime | $p+1-$ point count | $P_p(T)$ |
|---:|---|---:|---|
| 5 | Smooth | $-2$ | $1+2T+5T^2$ |
| 23 | Split node | $1$ | $1-T$ |

The count difference still gives the linear coefficient up to sign in this example. The split node changes the degree of the polynomial. One Frobenius eigenvalue contributes to the factor at 23 because the inertia-invariant part of the local Galois representation is one-dimensional. [Elliptic-curve Euler factors, MIT 18.783](https://ocw.mit.edu/courses/18-783-elliptic-curves-spring-2021/17d693389d2ad0a5e0627da111a08428_MIT18_783S21_Slides24.pdf#page=14)

**What the polynomial leaves out.** [Inertia](terminology.md#inertia-ramification) is the part of the local Galois group that acts trivially on the residue field. It can still act on the representation. The Weil–Deligne description retains a nilpotent operator $N$ that records the unipotent part of this action, called [monodromy](terminology.md#monodromy). A simple two-dimensional model shows why $N$ and Frobenius are separate data. Let Frobenius $\Phi$ multiply $e_1$ by $q$ and fix $e_2$. Let $N$ send $e_1$ to $e_2$ and $e_2$ to zero. Then $N^2=0$ and $N\Phi=q\Phi N$. The matrix $I+cN$ sends $e_1$ to $e_1+ce_2$, a shear that leaves $e_2$ fixed. Keeping only the line spanned by $e_2$ gives the factor $1-T$, while $N$ also records how the other direction maps into that line.

**Repository result.** The [monodromy definition](../Results/AllFields/Descent/Statement.lean#L102) expresses the unipotent inertia action through $\exp(cN)$. The [weight-monodromy statement](../Results/AllFields/Descent/Statement.lean#L139) includes an arithmetic clause in which powers of $N$ match Frobenius weight spaces on opposite sides of a central weight. The [top-level theorem](../Results/Main.lean#L203) bundles this with geometric and cohomological statements. The two-dimensional example illustrates the relation between $N$ and Frobenius. The Lean statements give the precise hypotheses for the general results.

For a next step, [Jesús Vilela's Moving Frames notes](https://github.com/jesusvilela/gln/blob/47e9ac2aa65a6ab062f33c1df23953d0cbf03ea9/MovingFrames/README.md) ask a concrete question about longer nilpotent chains. From vectors in $\ker N$, which can be reached by one or more applications of $N$? The notes link this question to the Weil–Deligne definitions in `Challenge.lean`.

At places above $\ell$, [de Rham](terminology.md#period-ring), crystalline, and semistable conditions supply additional comparison structure. At real and complex places, archimedean parameters supply [gamma factors](terminology.md#gamma-factor).

## 3. The same arithmetic has a spectral description

### Start with a finite Fourier analogy

> **Video companion — background:** [But what is the Fourier Transform?  A visual introduction.](https://www.youtube.com/watch?v=spUNpyF58BY) (3Blue1Brown). [More videos for this concept](media/video_library.md#fourier-automorphic).

On an eight-point cycle, define a neighbor operator

$$
(Tf)(j)=f(j-1)+f(j+1).
$$

The signals $f_k(j)=e^{2\pi ikj/8}$ are eigenvectors:

$$
Tf_k=2\cos(2\pi k/8)f_k.
$$

You already know the pattern from Fourier analysis: an operator becomes simple in its eigenbasis. The example program checks every mode numerically.

**Interpretation.** Automorphic eigenforms generalize the idea of a signal that simultaneously diagonalizes a structured family of operators. Their domain and operators are much richer than a cycle, but the spectral viewpoint survives.

### What changes in the automorphic setting

> **Video companion — optional graduate prerequisites:** [Modular forms: Introduction](https://www.youtube.com/watch?v=f8pjt9ivjjc) (Richard E Borcherds); [Modular forms: Hecke operators for forms](https://www.youtube.com/watch?v=i-WlIi6zTfY) (Richard E Borcherds). [More videos for this concept](media/video_library.md#fourier-automorphic).

The underlying groups are often $\mathrm{GL}_n$ over the [adeles](terminology.md#adele) $\mathbb A_F$. An adele combines the real/complex completions and all finite completions of a number field, with an integrality condition at almost every finite place. It is a restricted product, not a freely chosen independent value at every prime.

Automorphic functions satisfy arithmetic invariance and analytic regularity/growth conditions on an adelic quotient. **[Cuspidality](terminology.md#cusp-form)** removes contributions detected by specified unipotent averages, separating the cuspidal spectrum from boundary/induced contributions.

At an unramified place, [Hecke operators](terminology.md#hecke-eigenform) form a commuting algebra. Their joint [eigenvalues](terminology.md#eigenvalue) are packaged as a multiset of **[Satake parameters](terminology.md#satake-parameters)** $\lbrace u_{v,1},\ldots,u_{v,n}\rbrace $. A multiset is appropriate because basis changes do not choose an ordering.

The core correspondence matches these spectral parameters to normalized Frobenius eigenvalues. The repository's ordinary adelic cusp-form and Hecke definitions appear in [Ramanujan/Statement.lean](../GaussianModel/Ramanujan/Statement.lean#L26).

For conventional background on modular forms, Hecke operators, Dirichlet series, and geometric interpretations, Milne's notes provide a suitable bridge from this finite analogy. [Milne, Modular Functions and Modular Forms](https://www.jmilne.org/math/CourseNotes/mf.html).

### Arithmetic scale versus unitary scale

> **Video companion — background:** [Euler's formula with introductory group theory](https://www.youtube.com/watch?v=mvmuCPvRoWQ) (3Blue1Brown). [More videos for this concept](media/video_library.md#flows-transforms).

An arithmetic eigenvalue of pure weight $w$ has size $q^{w/2}$. The normalized eigenvalue

$$
u_{v,j}=\alpha_{v,j}/q_v^{w/2}
$$

has size 1. Our elliptic-curve example has weight 1, so $(-1\pm2i)/\sqrt5$ lies on the unit circle.

![Frobenius normalization](figures/frobenius-normalization.png)

The raw companion matrix need not be [unitary](terminology.md#hilbert-space) in the standard coordinate inner product. The eigenvalue statement is invariant under basis changes; a suitable invariant inner product is a separate part of the representation-theoretic picture.

## 4. L-functions assemble the local fingerprints

### The local factor is a determinant

> **Video companion — background:** [The determinant](https://www.youtube.com/watch?v=Ip3X9LOh2dk) (3Blue1Brown). [More videos for this concept](media/video_library.md#linear-algebra).

For a good local matrix $A_v$, define

$$
L_v(s)=\det(I-q_v^{-s}A_v)^{-1}
=\prod_j(1-\alpha_{v,j}q_v^{-s})^{-1}.
$$

For our elliptic curve at 5,

$$
L_5(s)=\frac{1}{1+2\cdot5^{-s}+5\cdot5^{-2s}}.
$$

At $s=2$, its value is $125/136\approx0.919118$. This is a [local factor](terminology.md#local-factor), not the global L-value.

A global L-function initially multiplies local factors in a right half-plane. The familiar special case is

$$
\zeta(s)=\prod_p(1-p^{-s})^{-1},\qquad\Re(s)\gt 1.
$$

The Python example approaches $\zeta(2)=\pi^2/6$ by finite products: using primes up to 100 gives approximately 1.641945; up to 10,000 gives 1.644918, compared with 1.644934.

### The global claims require additional structure

> **Video companion — background:** [But what is the Riemann hypothesis? Visualizing the zeta function](https://www.youtube.com/watch?v=sD0NjbwqlYw) (3Blue1Brown). [More videos for this concept](media/video_library.md#lfunctions-rh).

A [completed L-function](terminology.md#completed-l-function) incorporates archimedean gamma factors, [conductor](terminology.md#conductor) factors, and the correct exceptional local factors. [Analytic continuation](terminology.md#analytic-continuation) extends it beyond the [Euler product](terminology.md#euler-product)'s initial domain. A [functional equation](terminology.md#functional-equation) relates it to a dual object. Removing prescribed [poles](terminology.md#zero-pole) yields an entire object whose zero locations can then be discussed precisely.

These are different claims. Finite Euler-product calculations in $\Re(s)\gt 1$ do not establish continuation or zeros in the critical strip.

**Repository result.** The top-level theorem [riemann_hypothesis_standard_and_pairs](../Results/Main.lean#L132) bundles standard, isobaric, and pair L-function conclusions and includes Mathlib's ordinary `RiemannHypothesis`. Its concrete analytic contract is [GrandRiemannHypothesis/Statement.lean](../Results/Clauses/LFunctions/GrandRiemannHypothesis/Statement.lean#L22): entire completion, functional equation, zero line, conductor, dual parameters, and poles.

Normalization matters again. The unitary [critical line](terminology.md#critical-line) is $\Re(s)=1/2$. For an unnormalized arithmetic, pure weight $w$ L-function, the corresponding center is $(w+1)/2$. An elliptic-curve L-function therefore has arithmetic center 1. General norm twists shift zero lines; the repository explicitly tracks these shifts.

## 5. Functoriality: operations survive translation

> **Video companion — graduate prerequisites:** [Commutative algebra 20 Tensor products review](https://www.youtube.com/watch?v=608Do21fx9A) (Richard E Borcherds); [Categories 1 Introduction](https://www.youtube.com/watch?v=JOp7mH72Jlg) (Richard E Borcherds). [More videos for this concept](media/video_library.md#tensor-functoriality).

Suppose arithmetic data and automorphic data describe the same representation. Then operations on representations should produce corresponding operations on automorphic objects. This is the organizing idea behind [functoriality](terminology.md#functoriality).

| Operation | Eigenvalue rule | Rank rule | Arithmetic/automorphic interpretation |
|---|---|---|---|
| Direct sum | Combine multisets | Add | Semisimple sum / [isobaric sum](terminology.md#isobaric-multiplicity) |
| [Tensor product](terminology.md#tensor-product) | All $\alpha_i\beta_j$ | Multiply | Pair construction / tensor lift |
| Symmetric power, rank 2 | $\alpha^{m-j}\beta^j$, $0\le j\le m$ | $m+1$ | Symmetric-power lift |
| Dual | Invert eigenvalues | Same | Dual representation / contragredient |
| Base change at an unramified residue degree $f$ | $\alpha_i^f$ | Same | Restriction to a larger field |
| Induction from a field extension of degree $d$ | Assemble induced local data | Multiply by $d$ | Automorphic induction |

At 5, the tensor square of our two-dimensional example has eigenvalues

$$
(-1+2i)^2,\enspace 5,\enspace 5,\enspace (-1-2i)^2
=-3-4i,\enspace 5,\enspace 5,\enspace -3+4i.
$$

Its [trace](terminology.md#trace) is $(-2)^2=4$, [determinant](terminology.md#determinant) is $5^4=625$, and every eigenvalue has absolute value 5. Divide by 5 for unitary normalization: tensoring two weight-one objects produces weight two.

The tensor square is generally reducible: in characteristic zero,

$$
V\otimes V=\mathrm{Sym}^2V\oplus\wedge^2V.
$$

Here the [symmetric square](terminology.md#tensor-product) has eigenvalues $-3-4i,5,-3+4i$, while the [exterior square](terminology.md#tensor-product) contributes the other 5. A functorial lift need not be a single cuspidal form. Its constituents can form an isobaric sum; irreducibility is the relevant criterion for a single cuspidal constituent.

**Repository result.** [Corollaries/Statement.lean](../GaussianModel/Corollaries/Statement.lean#L59) formulates broad weak functoriality through homomorphisms of matrix groups. [RepresentationTheorems.lean](../GaussianModel/Corollaries/RepresentationTheorems.lean#L87) gives constituent/cuspidality criteria. The top-level [functoriality_all_representations](../Results/Main.lean#L170) carries the more extensive assembled statements.

**Interpretation.** The power of the dictionary is compositionality. A theorem about the shared representation can transport to multiple mathematical languages without rebuilding the entire theory for each operation. This is close to the reason a useful intermediate representation matters in a compiler.

## 6. The unusual foundation: real-valued rank and probability

The repository does not start every construction with an ordinary finite-dimensional vector space. Its [`Lin`](terminology.md#lin-world) structure begins with an additive group and selected subgroups of finite powers, with specified behavior under integer-matrix maps. Additional structures supply rank, sites, tensor products, degrees, and completion.

### Rank as normalized dimension

> **Video companion — background:** [Inverse matrices, column space and null space](https://www.youtube.com/watch?v=uQhTuRlWMxw) (3Blue1Brown); [Linear combinations, span, and basis vectors](https://www.youtube.com/watch?v=k7RM-ot2NWY) (3Blue1Brown). [More videos for this concept](media/video_library.md#rank-flags).

**Background model.** In a large vector space $\mathbb C^N$, set

$$
\mathop{\mathrm{rk}}(V)=\dim(V)/N.
$$

Then a 30-dimensional subspace of $\mathbb C^{100}$ has rank 0.3. A [real-valued rank](terminology.md#rank) is natural when taking limits of such normalized dimensions.

**Repository definition.** Rank satisfies exactness and a modular identity:

$$
\mathop{\mathrm{rk}}(A\vee B)+\mathop{\mathrm{rk}}(A\wedge B)
=\mathop{\mathrm{rk}}(A)+\mathop{\mathrm{rk}}(B).
$$

Here $\vee$ is span/sum and $\wedge$ is intersection. A [rank metric](terminology.md#rank) is

$$
d(A,B)=\mathop{\mathrm{rk}}(A\vee B)-\mathop{\mathrm{rk}}(A\wedge B).
$$

If two rank-0.60 coordinate subspaces share rank 0.55, their join has rank 0.65 and distance is 0.10. This is dimension disagreement, not angular distance: two almost parallel distinct lines still have zero-dimensional intersection in a finite-dimensional space.

See [LinearAlgebra/Basic.lean](../GaussianModel/Foundations/LinearAlgebra/Basic.lean#L68), [Rank.lean](../GaussianModel/Foundations/LinearAlgebra/Rank.lean#L8), and [Lattice.lean](../GaussianModel/Foundations/LinearAlgebra/Lattice.lean#L63).

### Flags encode distributions

> **Video companion — background:** [Why "probability of 0" does not mean "impossible"](https://www.youtube.com/watch?v=ZA4JkHKZM50) (3Blue1Brown); [Abstract vector spaces](https://www.youtube.com/watch?v=TgKwz5Ikpc8) (3Blue1Brown). [More videos for this concept](media/video_library.md#rank-flags).

A [flag](terminology.md#flag-filtration) here is a decreasing family of subspaces indexed by a real threshold. Its law satisfies

$$
\mu([t,\infty))=\mathop{\mathrm{rk}}(Y(t)).
$$

When total rank is 1, the right side behaves exactly like a probability tail. Intersections of threshold subspaces encode joint laws. Moments, [covariance](terminology.md#moments), and an $L^2$-style distance can then be expressed geometrically.

For a finite toy with weights $[-2,-1,0,0,1,3]$, let $Y(t)$ be the span of the coordinate vectors whose weights are at least $t$. Then $\mathop{\mathrm{rk}}Y(1)=2/6$, and $\mathop{\mathrm{rk}}Y(0)=4/6$. Ordinary rank is 6 and degree is 1; normalized rank is 1 and normalized degree is $1/6$. The [slope](terminology.md#degree-slope) is $1/6$ under either consistent normalization.

See [Flag/Defs.lean](../GaussianModel/Foundations/Flag/Defs.lean#L9).

### Gaussian readings and entropy

> **Video companion — background:** [A pretty reason why Gaussian + Gaussian = Gaussian](https://www.youtube.com/watch?v=d_qvLDhkg00) (3Blue1Brown); [Entropy (for data science) Clearly Explained!!!](https://www.youtube.com/watch?v=YtebGVx-Fxw) (StatQuest with Josh Starmer); [Mutual Information, Clearly Explained!!!](https://www.youtube.com/watch?v=eJIp_mgVLwE) (StatQuest with Josh Starmer). [More videos for this concept](media/video_library.md#probability-gaussian).

The Gaussian terminology has a genuine probabilistic meaning. If $Z_1,Z_2$ are independent standard normal variables, then

$$
X=Z_1+2Z_2,\qquad Y=2Z_1-Z_2
$$

have variances 5 and covariance $1\cdot2+2(-1)=0$. Because they are jointly Gaussian, they are independent. The simulation gives variances about 5.03 and covariance about 0.025 for 50,000 samples; the mathematical target is exact.

![Rank and Gaussian readings](figures/rank-and-gaussian.png)

In the source, readings are finitary observations or partitions of a finite data space. Two records are equivalent when a reading cannot distinguish them. [Entropy](terminology.md#entropy) measures the information revealed. The Gaussian construction assigns flags with specified normal laws and covariance, with distances controlled by conditional entropies.

For an equipartition into two equal classes, the reading entropy is $\log2$; two independent fair-bit readings jointly reveal $\log4$. The specialized reading-space construction can turn these into independent Gaussian coordinates with variance $\log2$.

See [Readings/Defs.lean](../GaussianModel/Foundations/Motives/Readings/Defs.lean#L44) and [SpacesOfReadings.lean](../Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean#L14).

**Interpretation.** This is an information-to-geometry interface: observations become geometric [subobjects](terminology.md#subspace-subobject); their ranks and intersections remember probabilities and correlations. It is richer than simulating normal variables because it must also support exact maps, tensor operations, arithmetic heights, and limits.

**Naming caution.** A separate proposition called `Gaussian` in `FormsAsCovers/Statement.lean` refers to the field $\mathbb Q(i)$, the fourth cyclotomic field. The normal-distribution foundation and that field-specific proposition are distinct uses of the same adjective.

### Sites, height, degree, and slope

Sites organize independent coordinates/support. Rank multiplies for tensor products on disjoint sites. [Height](terminology.md#height) records an arithmetic cost; degree is defined using volume minus height. Slope is degree divided by rank. Completeness and [conservative extensions](terminology.md#conservative-realization) let constructions survive limiting operations.

**Interpretation.** For a data engineer, sites resemble independent partitions of resources, rank resembles normalized information capacity, and height resembles a cost semantics. These are analogies. Rank is not defined to equal Shannon entropy, and arithmetic height is not runtime or memory usage.

The combined ambient structure is [`World`](terminology.md#lin-world): [TensorSubobjectAxioms.lean](../GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean#L97).

## 7. Riemann–Roch becomes a realization theorem

### A familiar constraint-counting idea

> **Video companion — classical graduate background:** [Riemann Roch  (Introduction)](https://www.youtube.com/watch?v=uRfbnJ2a-Bs) (Richard E Borcherds). [More videos for this concept](media/video_library.md#riemann-roch).

When solving linear equations, one predicts the number of free parameters by subtracting independent constraints from available variables. Geometry has a refined version: [Riemann–Roch](terminology.md#riemann-roch) relates sections, obstructions, degree, and rank. A **[section](terminology.md#section)** is a compatible choice of local values; it is closer to a solution satisfying all gluing conditions than to an arbitrary vector.

The repository's slope formulas make this accessible. For the relevant saturated [sheaf](terminology.md#sheaf) pair with slope distribution $\nu$, its variational quantities have the form

$$
H^0(w)=\int\max(\lambda+w,0)\thinspace d\nu(\lambda),\qquad
H^1(w)=\int\max(-\lambda-w,0)\thinspace d\nu(\lambda).
$$

This is a weighted ReLU applied to a slope spectrum. Their difference is linear in $w$: positive and negative parts cancel.

For slopes $[-2,-1,3]$ with weights $[0.2,0.3,0.5]$, total rank is 1 and degree is 0.8. At $w=0$, $H^0=1.5$, $H^1=0.7$; at $w=1$, $H^0=2.0$, $H^1=0.2$. The differences are 0.8 and 1.8.

```python
slopes = [-2, -1, 3]
weights = [.2, .3, .5]
def h0(w):
    return sum(r * max(s+w, 0) for r, s in zip(weights, slopes))
def h1(w):
    return sum(r * max(-s-w, 0) for r, s in zip(weights, slopes))
```

See [Sheaves/Slopes/Basic.lean](../GaussianModel/Foundations/Sheaves/Slopes/Basic.lean#L9) and [Steps.lean](../GaussianModel/Foundations/Sheaves/Slopes/Steps.lean#L195).

### What Theorem A adds

Initially these $H^0,H^1$ are variational quantities. **Repository result:** Theorem A realizes them through actual section objects after the permitted extensions, rescaling, and limits. A central identity is

$$
\mathop{\mathrm{rk}}(\Gamma(F)\cap T(w))=H^0(F;w).
$$

Here the displayed identity suppresses the stage parameter $k$, applies to admissible $F$, and uses $0\le w\le k$. The construction preserves the structural operations needed later: intersections, constants, tensor behavior, generation, and controlled exactness. It does not merely predict a number of solutions; it supplies a coherent setting in which the predicted ranks are realized.

The proof chooses increasingly accurate finite stages, preserves the required structure through conservative extensions, rescales, and takes an [ultralimit](terminology.md#limit-ultralimit). The limit removes approximation errors. This is an existence/realization argument, not a finite numerical recipe produced by the examples.

See [Statement/Curves.lean](../GaussianModel/Foundations/Statement/Curves.lean#L19), [RiemannRoch/Defs.lean](../GaussianModel/Foundations/RiemannRoch/Defs.lean#L38), and [RiemannRoch/Main.lean](../GaussianModel/Foundations/RiemannRoch/Main.lean#L85).

## 8. Codes, flows, crossings, and the RH mechanism

### A first picture: two wires that have to cross

Draw two wires on a flat sheet of paper, one running left to right and one running top to bottom. A wire here is just a line that carries a number from one end to the other, and it doesn't have to be straight. Somewhere the two have to cross. Could you fake that crossing using only flat pieces, where nothing ever crosses?

You can if you are allowed enough pieces. The question is whether you can always do it *cheaply*, with few, thin pieces. The repository says no, and its argument is a proof by contradiction:

1. Suppose cheap fakes always existed.
2. Then large calculations could be squeezed into small flat diagrams, with only a small error.
3. Build two of these diagrams so that one is meant to come out half a unit away from the other. Then choose an input on which they also have to agree. Whole-number differences are ignored throughout.
4. The errors are too small to hide the conflict. The gap between the two values must be within 1/5 of a half, and also within 1/5 of a whole number. Those ranges never meet: the first covers 0.3 to 0.7, and the second covers 0.8 to 1.2 and its whole-number shifts.

So cheap fakes cannot always exist, and a crossing has a real cost. The foundations use that cost to build the first geometric model that the rest of this section relies on.

Step 4 is the easy part, and you can check it yourself. The hard work is in steps 2 and 3, which take up most of the `PlanarCrossing` folder.

This is a simplified picture. In Lean, the "wires" are arrays of numbers and the "flat pieces" are thin square networks. See the [definition of a cheap crossing](../GaussianModel/Foundations/PlanarCrossing/Defs.lean#L34), the [half-unit contradiction](../GaussianModel/Foundations/PlanarCrossing/Compression/Diagonal.lean#L58), and the [finished claim](../GaussianModel/Foundations/PlanarCrossing/Main.lean#L17). The explanation draws on [ModDayJob's unofficial audit](https://github.com/ModDayJob/gln-independent-verification/blob/verification/verification/first_models/PROOF_AUDIT.md), which is still in progress.

**Two kinds of crossing.** These wires are not the crossings in the rest of this section. Those are places where a repeating path meets a shifted copy of itself, and they are what bring in the prime numbers.

### Arithmetic becomes a logarithmic flow

> **Video companion — continuous-flow intuition:** [How (and why) to raise e to the power of a matrix](https://www.youtube.com/watch?v=O85OWBJ2ayo) (3Blue1Brown). [More videos for this concept](media/video_library.md#flows-transforms).

A [flow group](terminology.md#flow) $Z$ has a real position map and compact phase/symmetry directions. Multiplication adds position. Arithmetic prime labels satisfy

$$
\mathop{\mathrm{pos}}(\mathop{\mathrm{cls}}(p))=\log p.
$$

Consequently multiplying by $p$ becomes shifting logarithmic time by $\log p$. A [theta code](terminology.md#theta-code) is an appropriately regular family of subspaces with height growth and prime congruence relations. It remembers both global scale and the local place attached to each prime.

Here “code” means a structured arithmetic family, not automatically an error-correcting code. Likewise the formal theta family is not simply the classical theta series $\sum_n e^{-\pi n^2t}$, although classical theta/Poisson ideas offer useful motivation.

See [Flow/Defs.lean](../GaussianModel/Foundations/Flow/Defs.lean#L7) and [Statement/Codes.lean](../GaussianModel/Foundations/Statement/Codes.lean#L33).

### What Theorem B adds

**Repository result:** The foundation's Theorem B supplies curve, sheaf, place, graph-kernel, section, and localized test-profile structures for a faithful Lipschitz code on a commutative Lie flow with independent prime classes. One representative constraint law is

$$
\mathop{\mathrm{rk}}(K(\psi)\cap T(w))
=\max\left(w-\int\psi,0\right).
$$

It says a profile of total mass $\int\psi$ consumes that much rank capacity. Profile maxima correspond to kernel intersections; translations of the profile have geometric counterparts. Arbitrarily small balanced bumps allow localization near the identity of the flow.

Several different statements in the repository are named `TheoremB`. This paragraph refers specifically to [Foundations/Statement/Curves.lean](../GaussianModel/Foundations/Statement/Curves.lean#L61), not the later abelian-variety reconstruction theorem.

### The geometric bound becomes an analytic zero restriction

> **Video companion — transform and zeta background:** [But what is a Laplace Transform?](https://www.youtube.com/watch?v=j0wJBEZdwLs) (3Blue1Brown); [But what is the Riemann hypothesis? Visualizing the zeta function](https://www.youtube.com/watch?v=sD0NjbwqlYw) (3Blue1Brown). [More videos for this concept](media/video_library.md#flows-transforms).

The visible proof spine is below. The [proof explorer](https://yepher.github.io/gln/proof_explorer.html) tells the same story in simpler words, split into different steps.

1. Gaussian/ranked foundations supply arithmetic codes and coherent section spaces.
2. Translated graph kernels turn orbit crossings into independent geometric constraints.
3. A generalized [Bézout](terminology.md#hodge-sign) argument bounds how many crossing constraints fit within the height budget.
4. Prime labels identify the relevant periodic orbit contributions.
5. The crossing bound yields a Weil-type prime/test-function inequality with a square-root scale.
6. Mellin/Laplace transforms turn the inequality into vanishing residue obstructions in $1/2\lt \Re(s)\lt 1$.
7. The analytic argument, together with the symmetry of the completed function, yields the critical-line conclusion.

Concrete proof entry points are [Orbits/Bezout.lean](../GaussianModel/Foundations/Orbits/Bezout.lean#L18), [Orbits/Theorems.lean](../GaussianModel/Foundations/Orbits/Theorems.lean#L17), [Theta/Main.lean](../GaussianModel/Foundations/Theta/Main.lean#L16), [Hecke/WeilInequality.lean](../GaussianModel/Foundations/Hecke/WeilInequality.lean#L129), and [RiemannHypothesisAndCodes.lean](../GaussianModel/Foundations/RiemannHypothesisAndCodes.lean#L9).

**Interpretation.** A hypothetical zero with real part $\beta\gt 1/2$ would produce an $X^\beta$-scale mode in an appropriately transformed arithmetic statistic. The geometric estimate admits only the relevant square-root-scale excess. The formal proof makes this argument through test functions and residues; this sentence is intuition rather than a substitute for that proof.

### Why unitarity points toward a critical line

> **Video companion — background:** [Euler's formula with introductory group theory](https://www.youtube.com/watch?v=mvmuCPvRoWQ) (3Blue1Brown); [How (and why) to raise e to the power of a matrix](https://www.youtube.com/watch?v=O85OWBJ2ayo) (3Blue1Brown). [More videos for this concept](media/video_library.md#flows-transforms).

For a scalar flow eigenmode $e^{\rho t}$, remove the arithmetic growth $e^{t/2}$. Its norm becomes

$$
\left|e^{(\rho-1/2)t}\right|=e^{(\Re\rho-1/2)t}.
$$

It preserves norm for every $t$ precisely when $\Re\rho=1/2$.

![Spectral scaling](figures/spectral-scaling.png)

This calculation explains why constructing the right positive/unitary geometric realization is powerful. Merely declaring an operator unitary would not prove that its spectrum is the desired zero set; establishing the realization is the substantive mathematical work.

At all ranks, the repository constructs [shtuka](terminology.md#shtuka) structures and uses Hodge/intersection sign relations. An offending zero would provide classes whose required intersection relations are incompatible with those signs. See [AllRanks/Main.lean](../GaussianModel/AllRanks/Main.lean#L7) and [HodgeSign/NoPairOfClasses.lean](../GaussianModel/AllRanks/HodgeSign/NoPairOfClasses.lean#L11).

The separate `PlanarCrossing` machinery, pictured [at the start of this section](#a-first-picture-two-wires-that-have-to-cross), contributes to a foundational seed/charged-bit existence construction. It should not be confused with the arithmetic periodic-orbit crossing estimate above.

## 9. Sharp bounds, distributions, and covers

### Ramanujan, Selberg, Sato–Tate, and RH answer different questions

| Statement | What it controls | Useful mental model |
|---|---|---|
| Ramanujan/[temperedness](terminology.md#ramanujan-tempered) | Size of each normalized local spectral parameter | Per-observation magnitude bound |
| [Selberg](terminology.md#selberg) bound | Lower bound for the relevant Laplace spectrum | Excluding low-frequency exceptional modes |
| [Sato–Tate](terminology.md#sato-tate) | Distribution of normalized prime fingerprints | Long-run law across primes |
| RH-type statements | Zero locations and associated cancellation/error estimates | Constraints on collective oscillation |

For determinant-one rank two, unit-circle parameters can be written $e^{\pm i\theta}$, so the normalized trace is $2\cos\theta\in[-2,2]$. A Sato–Tate law can say how those traces fill the interval. For an $\mathrm{SU}(2)$ law, the density is

$$
\frac{\sqrt{4-t^2}}{2\pi},\qquad -2\le t\le2.
$$

Uniformly sampling $\theta$ would instead give an arcsine density. Haar measure on $\mathrm{SU}(2)$ has a different angle weighting. Other arithmetic objects can have different compact groups and different laws.

![Observed trace distribution](figures/prime-traces.png)

This finite sample illustrates the distinction between a magnitude bound and a distribution. It does not establish equidistribution or an error term.

**Repository results:** [Results.ramanujan_selberg](../Results/Main.lean#L127) bundles the broad conclusions, including a classical congruence-form Selberg bound. Smaller intermediate Maass statements have narrower level hypotheses. The general compact-group distribution interface is [Corollaries/Statement.lean](../GaussianModel/Corollaries/Statement.lean#L42). The split-reductive Arthur-form extension is separately assembled in [Results/Beyond.lean](../Results/Beyond.lean#L9); it should not be paraphrased as an unrestricted claim that every automorphic representation of every reductive group is tempered.

### What “forms are covers” means

> **Video companion — topological prerequisite:** [Covering Spaces](https://www.youtube.com/watch?v=HXtI9_l1L9A) (NPTEL-NOC IITM). [More videos for this concept](media/video_library.md#covers-anabelian).

A [cover](terminology.md#cover) carries symmetry; a representation of its symmetry group produces matrices; Frobenius elements in that group yield prime-indexed eigenvalues. **Repository result:** an automorphic eigenform can be represented this way, with its Satake parameters matching those Frobenius spectra at almost every place in the basic statement. More extensive every-place compatibility appears in the assembled results.

See [FormsAsCovers/Statement.lean](../GaussianModel/FormsAsCovers/Statement.lean#L14) and [Results.cusp_forms_are_covers](../Results/Main.lean#L122).

**Teaching example.** The map $z\mapsto z^3$ on $\mathbb C^{\ast}$ has three sheets. Traveling once around the missing origin cycles them. Its monodromy matrix has eigenvalues $1,e^{2\pi i/3},e^{-2\pi i/3}$. It is unramified on $\mathbb C^{\ast}$; extending over 0 introduces ramification. This demonstrates how a cover produces a representation, but it is far simpler than the repository's arithmetic covers.

### Maass eigenvalue 1/4 and algebraicity

The Laplace eigenvalue and Hecke eigenvalues are different data. **Repository result:** the specified nonzero simultaneous Hecke eigenforms among Maass cusp forms of Laplace eigenvalue exactly 1/4 have algebraic Hecke eigenvalues. See [EigenvalueOneQuarter/Statement.lean](../AutomorphicForms/EigenvalueOneQuarter/Statement.lean#L8) and [Results.eigenvalue_one_quarter_implies_artin](../Results/Main.lean#L152).

Algebraic means satisfying a nonzero polynomial over $\mathbb Q$. It does not by itself say rational, low degree, or easy to reconstruct numerically.

## 10. p-adic geometry, motives, and reconstructing abelian varieties

### A different definition of small error

> **Video companion — undergraduate p-adic background:** [Introduction to number theory lecture 20. p-adic numbers.](https://www.youtube.com/watch?v=1HTq2zq2RtY) (Richard E Borcherds). [More videos for this concept](media/video_library.md#p-adic-hodge).

For the $p$-adic metric, divisibility by $p^n$ means smallness. Agreement modulo increasingly high powers gives increasingly accurate approximations. This is exact arithmetic completion, not ordinary floating-point precision.

The sums

$$
S_n=1+5+\cdots+5^{n-1}
$$

grow in the real metric but converge to $-1/4$ in $\mathbb Q_5$, because $4S_n+1=5^n$. The $5$-adic distance to $-1/4$ is $5^{-n}$.

### Period rings compare different realizations

> **Video companion — optional graduate background:** [Programa de Doutorado: Teoria de Hodge - Aula 01](https://www.youtube.com/watch?v=VIU1kKIo_74) (Instituto de Matemática Pura e Aplicada); [Weil conjectures 6: etale cohomology of a curve](https://www.youtube.com/watch?v=LP9e-z4BD5M) (Richard E Borcherds). [More videos for this concept](media/video_library.md#hodge-cohomology).

A variety yields several linear-algebraic views: topological/Betti [cohomology](terminology.md#cohomology), differential-form/de Rham cohomology, and [étale](terminology.md#etale) / $\ell$-adic cohomology with Galois action. [Period rings](terminology.md#period-ring) are comparison environments in which these views can be related while retaining filtrations and symmetries.

**Interpretation.** A period ring resembles a sufficiently rich common execution environment for two representations of the same mathematical object. The comparison preserves far more than raw dimension: it tracks filtrations, Frobenius, monodromy, and Galois actions.

The source has `PadicHodgeTheory/PeriodRings`, local/global de Rham theory, and explicit comparison clauses. The top-level [periodRings](../Results/Definitions.lean#L65) and `Results.words` include definition-comparison packages, helping relate the repository's implementations to the conventional interfaces.

### Fontaine–Mazur and the two-way dictionary

> **Video companion — Langlands overview, then optional graduate comparison theory:** [The Langlands Programme - Andrew Wiles](https://www.youtube.com/watch?v=ZFOPxZtlkig) (Oxford Mathematics); [Introduction to p-adic Hodge theory (Lecture 1) by Denis Benois](https://www.youtube.com/watch?v=zk8_hbE-w3o) (International Centre for Theoretical Sciences). [More videos for this concept](media/video_library.md#p-adic-hodge).

**Repository result.** Its broad automorphy formulation requires positive rank, continuity, irreducibility, ramification at only finitely many primes, and a de Rham condition. It supplies an automorphic object with twists, weights, and local matching tracked explicitly. See [Automorphy/NumberFields/Statement.lean](../Reciprocity/FontaineMazur/Automorphy/NumberFields/Statement.lean#L13).

The theorem named `ArithmeticRepresentationsAreDeRham` also has substantial hypotheses: a fixed number field of Frobenius coefficients, integrality, [purity](terminology.md#weight-purity) under every complex embedding, semisimplicity, continuity, and finite ramification. It is not a statement about arbitrary continuous representations. See [DeRham/Global/Statement.lean](../PadicHodgeTheory/DeRham/Global/Statement.lean#L9).

### Finite-image Artin results and the proof machinery

For finite-image representations, the repository supplies Strong Artin matching with automorphic forms and analytic Artin/Dedekind consequences. Irreducible constituents correspond to cuspidal constituents. In the holomorphy statement the nontriviality qualification matters: a trivial constituent supplies the familiar zeta-type pole rather than an entire factor. See [StrongArtinDedekind.lean](../ArtinConjecture/GaloisFields/Statements/MainTheorems/StrongArtinDedekind.lean#L13).

The large `ArtinConjecture` and `Reciprocity` trees develop families, deformation, cohomology, and [patching](terminology.md#deformation-patching) rather than simply listing the dictionary. A [deformation ring](terminology.md#deformation-patching) parametrizes nearby representations satisfying prescribed relations and local conditions. A Hecke ring parametrizes compatible operator eigensystems. Patching builds coherent limiting complexes/modules from controlled levels and forces the arithmetic point into their automorphic support: automorphic data must actually occur there.

**Interpretation.** Think of a family of compatible finite snapshots with exact transition maps. Constructing the global object requires consistency across the entire family, not merely a good fit at each isolated snapshot. The source uses Artinian quotient stages, complete local rings, cochain complexes, and limiting arguments to enforce that consistency. It should not be described as a numerical regression or an executable approximation algorithm.

A related strategy is [potential automorphy](terminology.md#deformation-patching): first extend the field until the representation has manageable local structure, prove automorphy there, then descend through controlled field extensions. Soluble layers allow an extension to be handled in stages. Ordinary regular-weight statements provide one organized starting point; the all-weights machinery supplies additional bridges and comparisons.

Representative proof entries are [Patching/FamilyRing.lean](../ArtinConjecture/GaloisFields/Families/Patching/FamilyRing.lean#L9), [ComplexesExistence.lean](../ArtinConjecture/GaloisFields/Families/Patching/ComplexesExistence.lean#L11), and [Support/Main.lean](../ArtinConjecture/AllFields/Assembly/Support/Main.lean#L90). The appendix describes their assembly in more detail.

### Motives and weights

> **Video companion — abelian-variety prerequisite, then optional specialist motives context:** [Barry Mazur, Abelian Varieties Lecture 1](https://www.youtube.com/watch?v=cIgkz0_pVL0) (Clay Mathematics Institute); [Richard Hain - 1/4 Universal mixed elliptic motives](https://www.youtube.com/watch?v=jq4UkIzEkYY) (Institut des Hautes Etudes Scientifiques (IHES)). [More videos for this concept](media/video_library.md#motives-shtukas).

A useful introductory view of a [motive](terminology.md#motive) is the shared arithmetic information realized by these different cohomology theories. The repository works with concrete [compatible systems](terminology.md#compatible-system), Frobenius data, weights, geometric realizations, and later motive/projector categories.

Purity of weight $w$ requires algebraic eigenvalues whose every complex conjugate has size $q^{w/2}$. This is stronger than a bound in one chosen embedding. Compatible systems express independence of $\ell$: matrices over different $\ell$-adic fields share common good-prime polynomials.

An elliptic curve has a two-dimensional [Tate module](terminology.md#tate-module) after tensoring with $\mathbb Q_\ell$. A $g$-dimensional abelian variety has dimension $2g$. An abelian variety over $\mathbb C$ looks analytically like $\mathbb C^g/\Lambda$ with a lattice of rank $2g$ and the additional algebraic/polarization conditions. Periods describe this lattice; torsion systems describe the arithmetic representation.

### Reconstruction from a small trace bound

**Repository result.** One theorem named Theorem B starts with a semisimple representation, unramified almost everywhere, with the specified density-one integral trace bound of square-root size. It splits the representation into a finite-image piece and a remaining piece such that some positive direct-sum multiple of the latter is realized by an abelian-variety Tate module.

The direct-sum multiple and the finite-image summand matter. The statement is not simply “every bounded-trace representation is exactly a Tate module.” Its definition is [AbelianVarieties/Statement/Main.lean](../Motives/Shtukas/AbelianVarieties/Statement/Main.lean#L9). Earlier proof interfaces take abelian-variety hypothesis packages; later classical-results assemblies supply the final conclusion internally. The final wrapper [ClassicalResults/Assembly/MainTheorems/Main.lean](../Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Main.lean#L9) includes `TheoremB 2`, and [Results.weights_zero_one_iff_abelian_varieties](../Results/Main.lean#L211) consumes it.

**Interpretation.** This reverses the normal data flow. Instead of starting with a geometric object and measuring its prime spectra, it recognizes when arithmetic spectra force a geometric origin.

### What a shtuka contributes here

> **Video companion — optional conventional local-shtuka context:** [Jared Weinstein - 1/2 Local Shtukas and the Langlands Program](https://www.youtube.com/watch?v=vsaPXP3p2QM) (Institut des Hautes Etudes Scientifiques (IHES)). [More videos for this concept](media/video_library.md#motives-shtukas).

Introduce a shtuka as an object encoding a controlled modification together with a Frobenius/translation comparison. In the repository's generalized setting, its actual definition is formulated through ranked tensor lattices, profile kernels, scaling, and compatibility laws. That formal definition is more useful here than importing every classical function-field detail by analogy.

[Results/Clauses/Defs/Shtuka.lean](../Results/Clauses/Defs/Shtuka.lean#L34) is a relatively compact entry point: coefficients and profiles produce kernels, with extension, scaling, complement, rank, and addition rules. Shtukas provide the geometric compatibility needed to convert arithmetic constraints into section/intersection arguments.

For a comparison with the classical definition, [Will McGinnis's shtuka notes](https://github.com/willmcginnis/gln/blob/2562e873cf8eb413466d36b07b0b165e3524d13c/ShtukaNotes/COMPARISON.md) line up four constructions from the library against the usual ingredients, including legs, a bundle, and a Frobenius isomorphism. The table marks which comparisons come from Lean lemmas and which come from reading definitions.

## 11. Anabelian geometry reverses another arrow

### Recovering geometry from all its covers

> **Video companion — topological prerequisites:** [Algebraic Topology 2: Introduction to Fundamental Group](https://www.youtube.com/watch?v=wCMUpUs6tt8) (Math at Andrews University); [Covering Spaces](https://www.youtube.com/watch?v=HXtI9_l1L9A) (NPTEL-NOC IITM). [More videos for this concept](media/video_library.md#covers-anabelian).

A single matrix or cohomology space loses information. The system of all finite étale covers retains noncommutative information: how sheets permute, how covers refine each other, and how arithmetic symmetries act.

For a geometrically connected curve $X/F$, the arithmetic [fundamental group](terminology.md#fundamental-group) fits into

$$
1\longrightarrow\pi_1(X_{\overline F})
\longrightarrow\pi_1(X)
\longrightarrow G_F\longrightarrow1.
$$

The geometric group remembers covering topology; the quotient records the field's symmetries. Abelianization discards commutators, much as aggregate statistics discard ordering and interaction information.

**Interpretation.** [Anabelian](terminology.md#anabelian-section) reconstruction asks whether the complete arithmetic covering protocol determines the underlying geometry. Retaining all finite covers and their compatibility is closer to retaining a rich behavioral specification than to retaining one checksum.

### Rational points become sections

> **Video companion — optional specialist context; p-adic setting:** [Prof. Jakob Stix](https://www.youtube.com/watch?v=cBVhUpUEVv0) (INI Seminar Room 1). [More videos for this concept](media/video_library.md#covers-anabelian).

A rational point supplies a section of the projection to $G_F$: its fiber gives compatible arithmetic actions throughout the covering system.

**Repository result.** For a smooth proper geometrically connected curve of genus at least 2 over a number field, rational points correspond to geometric conjugacy classes of continuous sections. The properness, genus, base-field, topology, and conjugacy qualifications are part of the statement. See [SectionConjecture/Statement/Schemes.lean](../AnabelianGeometry/SectionConjecture/Statement/Schemes.lean#L88).

Other branches address pro-p group maps, field embeddings, reconstruction, cusps, towers, and uniqueness. They use additional local, Hodge–Tate, inertia, or surface-group recognition conditions; they are not claims that every abstract group determines every variety.

### Why this belongs with reciprocity

[ReciprocityLaw/Statement.lean](../AnabelianGeometry/ReciprocityLaw/Statement.lean#L44) relates curve realization of the specified group extension to local curve behavior, curve-like weights, Weil-number layers, and automorphic layers. The layers run over open subgroups, so the statement tests a compatible tower, not just one linear approximation.

This links the reconstruction and automorphic stories: the arithmetic spectra of the layers become recognition signals for geometry. The source also supplies examples of extensions that are geometric and extensions that are not; satisfying the formal group shape alone is insufficient.

### “Points are zeros” has a specific meaning

This phrase in `GaussianModel/RationalPoints` concerns generalized point classes and a Hilbert space $H^1$. Heights give a pairing, translations scale by $e^{t/2}$ times a unitary flow, and spectral multiplicities are compared with orders of L-function zeros. Under the stated hard ambient-structure conditions, bounds become equalities.

See [RationalPoints/Statement/Theorems.lean](../GaussianModel/RationalPoints/Statement/Theorems.lean#L142). The geometric coordinates involve commuting endomorphisms satisfying an elliptic equation. It should not be read as a claim that each decimal zeta zero is an ordinary rational point or as a general-purpose algorithm for solving arbitrary Diophantine equations.

## 12. p-curvature: local congruences recognize algebraic solutions

### The first-principles question

> **Video companion — background:** [Differential equations, a tourist's guide](https://www.youtube.com/watch?v=p_di4Zn4wz4) (3Blue1Brown). [More videos for this concept](media/video_library.md#differential-pcurvature).

A differential equation with rational coefficients can have algebraic solutions, such as $y=\sqrt x$, or transcendental ones, such as $e^x$. Reducing the equation modulo primes reveals additional structure because repeated differentiation behaves differently in characteristic $p$.

For a [connection](terminology.md#connection) $\nabla$, [p-curvature](terminology.md#p-curvature) measures the difference between $\nabla_D^p$ and $\nabla_{D^p}$. It is distinct from ordinary analytic curvature.

The repository gives a concrete polynomial-matrix recurrence for

$$
q(x)y'(x)=A(x)y(x):
\qquad H_0=I,\quad H_{n+1}=qH_n'-nq'H_n+H_nA.
$$

See [Statement/Curvature.lean](../PCurvature/Statement/Curvature.lean#L8).

### Two exact scalar examples

> **Video companion — optional specialist context; a different nonabelian extension:** [Daniel Litt - The Non-Abelian p-Curvature Conjecture](https://www.youtube.com/watch?v=LgWu-oG5WeA) (Institut des Hautes Etudes Scientifiques (IHES)). [More videos for this concept](media/video_library.md#differential-pcurvature).

For $q=x,A=a$, one obtains

$$
H_n=a(a-1)\cdots(a-n+1),\qquad H_p=a^p-a\pmod p.
$$

For $a=1/2$ and odd primes, this vanishes. The solution is algebraic: $y^2=x$.

For $q=1,A=1$, every $H_n=1$, so the test is nonzero at every prime. The solution is $e^x$.

```python
for p in (3, 5, 7, 11):
    a = pow(2, -1, p)
    h = 1
    for k in range(p):
        h = h * (a-k) % p
    print(p, h, 1)  # sqrt(x) H_p, exp(x) H_p
```

The companion program also reports the connection convention $\nabla=D-a/x$, for which the exponential coefficient is −1 instead of +1. The zero/nonzero conclusion agrees; the signs belong to different conventions.

**Repository result.** Vanishing for every sufficiently large prime implies algebraicity of the specified formal solutions. The geometric form gives finite étale trivialization/finite monodromy, and the Katz form characterizes the relevant differential Galois Lie algebra through p-curvatures. See [PCurvature/Statement.lean](../PCurvature/Statement.lean#L9), [Main.lean](../PCurvature/Main.lean#L6), and `GrothendieckKatz/Statement.lean`.

The few displayed primes illustrate a mechanism. They do not establish an “all sufficiently large primes” hypothesis.

## 13. Heights, finiteness, and unlikely intersections

### Height measures arithmetic size

> **Video companion — introductory research survey:** [An introduction to the abc conjecture - Héctor Pastén Vásquez](https://www.youtube.com/watch?v=vJA46YNhNeY) (Institute for Advanced Study). [More videos for this concept](media/video_library.md#abc-heights).

For a reduced rational $u/v$, logarithmic height is roughly $\log\max(|u|,|v|)$. It plays a role analogous to bit length. Number-field [discriminants](terminology.md#discriminant) measure a different arithmetic complexity related to ramification.

For an integer $m$, its [radical](terminology.md#radical-abc) $\mathop{\mathrm{rad}}(m)$ is the product of its distinct prime divisors. It remembers prime support while forgetting exponents. Thus $\mathop{\mathrm{rad}}(2^3 3^2)=6$.

The abc statement compares the size of a coprime additive relation $a+b=c$ with the distinct-prime support of $abc$:

$$
c\le K(\varepsilon)\mathop{\mathrm{rad}}(abc)^{1+\varepsilon}.
$$

For $1+8=9$, the radical is 6 and $\log9/\log6\approx1.2263$. The theorem does not demand that every triple have ratio at most 1: the $\varepsilon$-dependent constant is essential.

**Repository result.** `AbcConjecture/NumberFields` contains uniform number-field versions, discriminant terms, and effective versions. See [Foundations/Statement.lean](../AbcConjecture/NumberFields/Foundations/Statement.lean#L10), [Main.lean](../AbcConjecture/NumberFields/Main.lean#L11), and [Effective/Main.lean](../AbcConjecture/NumberFields/Effective/Main.lean#L25).

The visible proof architecture converts a hypothetical excessive-height point to controlled integral polynomial data, imposes local vanishing/certificate conditions, and compares degree/height budgets. The effective pipeline carries explicit bounds through its transformations. This is another place where an engineering analogy to a pipeline carrying resource bounds and certificates is helpful.

### Periods, isogenies, and Mumford–Tate

> **Video companion — graduate background:** [Math 679 / Lecture 3: Abelian varieties (analytic theory)](https://www.youtube.com/watch?v=5RClT-nQvSY) (Andrew Snowden); [Barry Mazur, Abelian Varieties Lecture 1](https://www.youtube.com/watch?v=cIgkz0_pVL0) (Clay Mathematics Institute). [More videos for this concept](media/video_library.md#abelian-periods).

An [isogeny](terminology.md#isogeny) is a surjective homomorphism of abelian varieties with finite kernel. Period estimates, height bounds, and small lattice generators constrain which isogenies and endomorphisms can occur. [Mumford–Tate](terminology.md#mumford-tate) comparisons connect symmetries visible in complex Hodge/period data to those visible in $p$-adic Galois data.

The `AbelianVarieties` branch develops theta coordinates, period bounds, isogeny estimates, Hodge/Tate comparisons, and uniform bounds. Some intermediate statements have explicit hypotheses such as `_OfAbc`; those are interfaces to be supplied by earlier results, not assumptions to silently delete when reading a single file.

**Effective does not mean practical.** An explicit bound in [UniformBounds/Basic.lean](../AbelianVarieties/UniformBounds/Basic.lean#L9) is

$$
\bigl(\mathop{\mathrm{ack}}(6,g+9)d\bigr)^{\mathop{\mathrm{ack}}(6,g+9)}.
$$

Such an Ackermann-sized bound can give mathematical termination without a feasible search. That distinction matters when considering applications.

### Unlikely intersections detect hidden structure

> **Video companion — graduate/research survey:** [The Zilber-Pink conjecture - Jonathan Pila](https://www.youtube.com/watch?v=ANtblz4jTts) (Institute for Advanced Study). [More videos for this concept](media/video_library.md#unlikely-intersections).

In an ambient variety of dimension $N$, independently imposed conditions of codimensions $r$ and $s$ suggest dimension $N-r-s$. A larger intersection suggests a dependency or additional structure.

Zilber–Pink theory studies these atypical intersections with **special** loci, where special means specified extra algebraic symmetry or relations. In moduli spaces, such loci can represent objects with extra endomorphisms or related structures.

**Teaching example.** Inside $(\mathbb C^{\ast})^2$, impose $x+y=1$ and require both coordinates to be roots of unity. Since both have absolute value 1,

$$
1=|1-x|^2=2-2\Re(x),
$$

so $x=e^{\pm i\pi/3}$, and $y$ is its conjugate. Exactly two points remain. This is an elementary exceptional-intersection example, not the general theorem's proof.

**Repository results.** The Siegel/Shimura branches define [defect](terminology.md#special-defect), optimal subvarieties, and atypical dimension inequalities, then state finiteness and effective bounds. See [Siegel/Statement.lean](../ZilberPink/Siegel/Statement.lean#L56), [Siegel/Assembly/Main.lean](../ZilberPink/Siegel/Assembly/Main.lean#L812), and [SiegelEffective/Statement.lean](../ZilberPink/SiegelEffective/Statement.lean#L34). Torus and elliptic-power interfaces carry their own relative-height or curve hypotheses.

### Resolution supplies robust geometric inputs

> **Video companion — classical geometry prerequisite:** [algebraic geometry 34 Blowing up a point](https://www.youtube.com/watch?v=dGnfONlZwhQ) (Richard E Borcherds). [More videos for this concept](media/video_library.md#blowups-schemes).

The algebraic-geometry infrastructure develops blowups, flattening, compactification, and characteristic-zero resolution compatible with the indicated smooth maps and field changes.

For the cusp $y^2=x^3$, use the [blowup](terminology.md#blowup-resolution) chart $y=ux$. Removing the exceptional factor gives the strict transform $u^2=x$, parametrized by $x=u^2,y=u^3$, a smooth curve. This one chart illustrates separating a singular direction; a complete functorial resolution theorem also controls the exceptional locus, centers, gluing, and compatibility.

See [Resolution/Statement.lean](../AlgebraicGeometry/Resolution/Statement.lean#L123) and [MainTheorem.lean](../AlgebraicGeometry/Resolution/MainTheorem.lean#L69). The stated resolution scope is characteristic zero.

## 14. Read the Lean as a network of mathematical contracts

> **Video companion — formalization context:** [The Future of Mathematics?](https://www.youtube.com/watch?v=Dp-mQ3HxgDE) (Microsoft Research); [Terence Tao, "Machine Assisted Proof"](https://www.youtube.com/watch?v=AayZuuDDKP0) (Joint Mathematics Meetings). [More videos for this concept](media/video_library.md#lean-proofs).

> **See it as a map:** the [proof explorer](https://yepher.github.io/gln/proof_explorer.html) follows four proofs step by step, then lets you open the Lean files each step builds on.

### The repository's front doors

`README.md` directs the reader to `Challenge.lean`. `comparator.json` identifies `Challenge` as the challenge module, `Results.All` as the solution module, and names the matched results. `Results.Main`, `Results.Definitions`, and `Results.Beyond` expose assembled theorems. The many `Statement`, `Defs`, `Main`, and `Assembly` modules separate interfaces from their constructions and consequences.

`Challenge.lean` is valuable as a compact specification: its named declarations show the vocabulary and final contracts without traversing the entire implementation. Its placeholder proof bodies should not be confused with the proof bodies in the solution tree. For understanding, read a theorem type there, unfold the definitions of its named propositions, then follow the corresponding result and a representative proof spine.

### A tiny decoding key

```lean
def Property : Prop := ...
theorem property_holds : Property := ...
```

The first line defines a proposition. The second supplies a proof of it. The definition's presence alone does not establish it.

```lean
theorem combine (h : P) : Q := ...
```

This consumes a proof of $P$ and produces a proof of $Q$. A later assembly may supply $P$ internally. An intermediate hypothesis is not necessarily an unresolved assumption in the final result.

| Lean notation | Reading |
|---|---|
| `[Field F] [NumberField F]` | Required structures/certificates about $F$ |
| `∀ x, ...` | For every $x$ |
| `∃ x, ...` | There exists an $x$ |
| `∃! x, ...` | There exists exactly one $x$ |
| `P ∧ Q` | Both statements, with both proofs |
| `⟨p, q⟩` | Construct a tuple/record, often the two proofs above |
| `h.1`, `h.2` | Project components of a conjunction/record |
| `by ...` | Tactic-mode construction of a proof term |
| [`noncomputable`](terminology.md#noncomputable) | Definition may use mathematical choices without an extracted algorithm |
| `type_of% @t` | Reuse the full type of the referenced declaration |

Lean's propositions-as-types interpretation explains why theorem proofs behave like typed programs and implication behaves like a function consuming a proof. [Theorem Proving in Lean, Propositions and Proofs](https://lean-lang.org/theorem_proving_in_lean4/Propositions-and-Proofs/).

Large tuple-building proofs in `Results.Main` are integration layers. They gather established components into the public theorem bundle; the mathematical novelty often sits far below, in geometry, approximation, rank, and analytic bridge lemmas.

The name `Known`, `Claim`, `Hypotheses`, or `TheoremB` is insufficient to determine status. Inspect its type, the theorem supplying it, and the final assembly. The detailed notes trace several such cases, including the internally supplied all-weights and abelian-variety packages.

## 15. How this differs from conventional mathematics

The final targets use conventional objects: number fields, adeles, schemes, complex analytic functions, matrix representations, differential equations, and familiar conjecture statements. The distinctive feature is an additional construction layer and the reach of its bridges.

| Conventional viewpoint | Distinctive emphasis in this repository |
|---|---|
| Finite-dimensional linear algebra over a chosen field | Completed ranked subobject systems, beginning from less structure and allowing real-valued rank |
| Probability as measurable random variables | Distributions and covariance also encoded through ranked flags and intersections |
| Geometry supplied before section/cohomology calculations | Realization theorems construct coherent geometry/sections from structured codes and slope data |
| Prime observations as local arithmetic data | Logarithmic flow and orbit machinery organize them geometrically |
| Separate analytic treatment of many L-functions | Common code, cover, Hodge-sign, and representation mechanisms produce families of analytic results |
| A geometric object gives a representation | Recognition theorems also recover geometry from compatible arithmetic/covering data |

This is not a replacement for ordinary logic or a redefinition of integer arithmetic. It is a proposed common geometric machinery within ordinary formal mathematics. Taking it as accurate, as we do here, means exploring how those constructions deliver their stated interfaces.

The broad arithmetic–automorphic aspiration is also the conventional Langlands framework. The historical source introduces functoriality and L-group ideas; the repository's particular ranked/Gaussian constructions are its own route toward an extensive collection of such results. [Langlands, Letter to André Weil and related documents](https://publications.ias.edu/rpl/section/21).

## 16. What becomes possible if the stated theory is correct

The following are deductions accepting the applicable repository results and their hypotheses.

**A common classification interface.** More arithmetic and automorphic objects can be identified through compatible local parameters, with uniqueness and operations available in a shared representation framework. This supports systematic transport of results across mathematical languages.

**Uniform analytic control.** Large families of arithmetic/automorphic L-functions acquire continuation, functional equations, pole descriptions, zero restrictions, and cancellation statements through common structural mechanisms. Correct bad factors and normalizations remain essential.

**Recognition and reconstruction.** Arithmetic spectra satisfying strong conditions can force a geometric origin, including abelian-variety realizations; rich arithmetic covering systems can determine curves or points under the stated anabelian hypotheses.

**Arithmetic differential-equation criteria.** Congruence behavior of p-curvature can imply algebraicity and finite monodromy. The “almost every prime” condition is global arithmetic input, not a finite test certificate by itself.

**Finiteness and effective searches.** Height, period, isogeny, and special-locus bounds can convert some existence/finiteness questions into bounded searches. Enormous bounds may make these searches infeasible.

**A reusable formal library.** Definitions, compatibility results, and proofs become composable dependencies. The software-engineering value is the ability to reuse exact contracts and keep normalization/field-change details explicit.

None of these deductions alone supplies a fast universal equation solver, an efficient constructor for every existential object, or a proof from a finite collection of numerical samples. `∃`, `noncomputable`, ultralimits, explicit computability, and practical implementations describe different levels of computational access.

## 17. A practical learning route

Use the [short video starting route](media/video_library.md#start-here) or jump to a concept in the [video topic map](media/video_library.md#topic-map) as you read.

1. **Run the finite examples.** Understand exactly how point counts determine $a_p$, how $a_p$ determines a polynomial, and how the polynomial determines recurrences and Euler factors.
2. **Change normalization deliberately.** Check arithmetic versus unitary eigenvalues, trace ranges, weight under tensor products, and the shifted L-function center.
3. **Read one reciprocity contract.** Identify its input hypotheses, its matching polynomial convention, its uniqueness notion, and its all-place versus almost-all-place conclusion.
4. **Learn the ranked substrate.** Work through normalized coordinate subspaces, rank distance, flags, Gaussian covariance, and the distinction between rank and entropy.
5. **Understand one realization theorem.** Follow variational $H^0$ to actual section ranks; understand why compatibility and limits are necessary.
6. **Trace the RH spine.** Code → sections → graph kernels → crossing budget → Weil inequality → analytic residue exclusion. Treat the arrows as separate mathematical tasks.
7. **Follow one inverse theorem.** Choose abelian-variety reconstruction, sections-to-points, or p-curvature-to-algebraicity. Compare the information required by each.
8. **Explore a branch in depth.** Use the source map and detailed notes for precise entry files instead of reading the 129,497-file tree alphabetically.

A useful self-check is to explain the $p=5$ example in four sentences: what was counted, what polynomial it produced, how normalization changed the eigenvalues, and how those eigenvalues enter a local L-factor. Once those sentences are clear, the repository's much larger constructions have a concrete mathematical interface to attach to.
