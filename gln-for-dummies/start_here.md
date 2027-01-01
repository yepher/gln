# Start here: gln in one page

You don't need advanced math for this page. If you can do arithmetic and are curious, you can follow it. It takes about five minutes, and you can stop at the end and still have the main idea.

> **What this is:** an unofficial companion that explains what this repository says. It takes the math at face value and does not check whether it is right. Others are checking: [see where that stands](#has-anyone-checked-this).

## The big idea

**Two very different parts of mathematics seem to be describing the same hidden things.**

One part is about whole numbers and equations. The other is about waves and symmetry, closer to the study of sound. You would not expect them to have much to do with each other. But if you take the right kind of "fingerprint" from each side, the fingerprints match.

Picture two lands far apart, with a bridge being built between them. A problem that is stuck on one side can be carried across and solved on the other.

The plan for that bridge is called the [**Langlands program**](https://www.youtube.com/watch?v=_bJeKUosqoY). It has been a major goal in mathematics since the 1960s. This repository claims to have built a very large part of it, and to have solved several famous problems along the way.

## What a fingerprint looks like

Take one equation:

**y² = x³ − x + 1**

Instead of using all numbers, use a clock with only five hours: 0, 1, 2, 3, 4. After 4 you go back to 0, so 7 becomes 2 and 25 becomes 0.

Now try every x, and look for a y that makes the equation true:

| x | x³ − x + 1 | On the 5-hour clock | y values that work |
|---:|---:|---:|---|
| 0 | 1 | 1 | 1 and 4 |
| 1 | 1 | 1 | 1 and 4 |
| 2 | 7 | 2 | none |
| 3 | 25 | 0 | 0 |
| 4 | 61 | 1 | 1 and 4 |

Here are those solutions as dots, with x along the bottom and y up the side:

<a href="https://github.com/yepher/MathProofBound"><img src="figures/app/points-on-5-hour-clock.png" alt="Seven dots on a 5-by-5 grid: (0,1), (0,4), (1,1), (1,4), (3,0), (4,1), and (4,4)" width="380"></a>

That is 7 solutions. Mathematicians also count one extra point "at infinity", which makes **8**.

A rough first guess for a clock of size 5 is 5 + 1 = **6**. We are off by 2. That small miss is the interesting part.

Repeat this with other prime-sized clocks where the curve stays smooth:

| Clock size | First guess | Actual count | Guess minus actual |
|---:|---:|---:|---:|
| 3 | 4 | 7 | −3 |
| 5 | 6 | 8 | −2 |
| 7 | 8 | 12 | −4 |
| 11 | 12 | 10 | 2 |
| 13 | 14 | 19 | −5 |
| 17 | 18 | 14 | 4 |

The last column gives the equation's **fingerprint** at these primes. For this equation, the two exceptions are 2 and 23. At those primes the curve develops a singularity, so its fingerprint uses a different rule. [See what happens at 23.](understanding_gln.md#what-happens-at-the-exceptional-primes)

**Why only prime-sized clocks?** Because the primes determine the rest. In the full list of numbers, number 3 is −3 and number 5 is −2. Multiply them and you get number 15, which is 6. Similar rules fill in every other number, so the primes are all you need.

## The surprise

On the other side of mathematics there are special, extremely symmetric wave-like functions. Each one has its own list of numbers, a bit like the list of pure tones that make up a musical note.

For our equation, there is one of these functions whose list **matches the fingerprint**. Nobody put the match there. It is a fact about numbers.

You can see how special these functions are by testing one. This one belongs to a different equation, y² = x(x − 5)(x + 27). The line is the function, and the rings are its mirror image:

[![Two pictures of the same test. On the left, the function passes: every ring sits on the line. On the right, one number has been changed and the rings drift off the line.](figures/app/mirror-test.png)](https://github.com/yepher/MathProofBound)

On the left, the function was built from the equation's fingerprint, and every ring lands on the line. On the right, one number in its list was changed from −4 to −3, and the mirror image no longer fits. A test like this is strong evidence, but not a proof.

For equations of this kind, that match was already proved, in work by Andrew Wiles and others that also led to the proof of Fermat's Last Theorem. This repository claims matches like it in far greater generality.

## Why anyone cares

A match is a way across the bridge. A question that is hopeless on one side may be manageable on the other.

**Fermat's Last Theorem** is the famous example. It says that aⁿ + bⁿ = cⁿ has no solutions in positive whole numbers when n is more than 2. People tried to prove it for about 350 years. The proof that finally worked went like this:

1. Suppose there were a solution. You could use it to build a very strange curve.
2. That curve would be too strange to match any wave.
3. Andrew Wiles, with Richard Taylor, proved that every curve of that kind does match a wave.
4. So the strange curve can't exist, and neither can the solution.

Here are some of the things the repository says follow from its work:

- **The Riemann hypothesis**, a famous question about how regularly the prime numbers are spread out.
- **The abc conjecture**, about how adding numbers interacts with the primes that divide them.
- **Working backwards**: in some cases, recovering a shape from its fingerprint or its symmetries.

## What is unusual about this repository

**It is written as code.** The proofs are in a language called Lean. A program checks that each step follows from the ones before it, much as a compiler checks types. There are about 18 million lines in roughly 129,500 files. Nobody expects you to read them all. This guide's authors did not, and did not run the checker either, but [someone else has](#has-anyone-checked-this).

**It uses a different kind of geometry.** Normally a line has dimension 1 and a plane has dimension 2. Here, size can also be a fraction, like 0.3, meaning "30% of the whole space". That lets the author use ideas from probability, including the bell curve, to do geometry. The bell curve is also called the *Gaussian*, which is why you will see that word in folder names.

## Has anyone checked this?

Yes. Andrew Sutherland, a mathematician at MIT, ran [an independent check of the Lean proofs](https://math.mit.edu/~drew/gln/). As of December 31, 2026:

- **6 of 8 checks passed**, using several separate proof-checking programs.
- **2 gave no verdict**, because the proof file was too large for one of those programs.
- **Nothing was rejected**, and the proofs use only Lean's three standard axioms.

Two things to keep in mind:

- **Do the statements mean what their names say?** A checker confirms that each proof follows from its definitions. It cannot tell you whether those definitions match the famous problems. Sutherland's page says this is a separate question, and it takes experts to answer.
- **The abc conjecture is not listed in that check.** A [separate check](https://math.mit.edu/~drew/abc-lean/) of an abc proof in a different repository passed, with the same caution about what the statements mean.

## Six words to know

| Word | Plain meaning |
|---|---|
| **Prime** | A whole number above 1 that only 1 and itself divide evenly: 2, 3, 5, 7, 11… |
| **Symmetry** | A change that leaves something looking the same, like turning a square by 90 degrees. |
| **Matrix** | A grid of numbers that describes a change, such as a turn or a stretch. |
| **GLₙ ("gln")** | All the n-by-n matrices whose change can be undone. This is where the repository gets its name. |
| **Spectrum** | The basic "tones" that something is built from. |
| **L-function** | One function that packs together a local factor from every prime. |

## If you remember only three things

1. The point-count differences give a **fingerprint** at the primes where the curve stays smooth.
2. The same fingerprints appear in the world of **waves and symmetry**.
3. This repository claims to show **why they match**, in great generality, using proofs a computer can check.

If that makes sense, you have the main idea. You can stop here.

<sub>The dot and mirror pictures come from [MathProofBound](https://github.com/yepher/MathProofBound), a companion Mac app.</sub>

## Want more?

Pick one:

- **Watch:** [What makes GLₙ special?](https://youtu.be/kdQEZrHbiQc), a 2½-minute overview.
- **Try it:** run `python3 examples.py` in this folder to compute the fingerprint yourself. It needs nothing but Python.
- **Explore:** use [MathProofBound](https://github.com/yepher/MathProofBound), a companion Mac app, to count points, watch a curve break at 23, and run the mirror test yourself. [Download it](https://github.com/yepher/MathProofBound/releases/latest) for macOS 14 or later.
- **See how the proofs work:** open the [proof explorer](https://yepher.github.io/gln/proof_explorer.html) and follow a famous result one step at a time.
- **Go deeper:** read Chapter 1 of [Understanding gln](understanding_gln.md), which begins with this same equation. The guide gets much harder from Chapter 2, so keep the [plain-language glossary](terminology.md) open, and feel free to skip around.
