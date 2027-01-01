# gln-for-dummies

**New to all of this? Read [gln in one page](start_here.md) first. No advanced math needed.**

For the full guide, read [Understanding gln](understanding_gln.md), a gradual introduction from finite prime calculations to the repository's ranked/Gaussian constructions, reciprocity, L-functions, and geometric recognition results.

Then use:

- [Plain-language terminology](terminology.md), starting with [associated spectra](terminology.md#associated-spectra) and [L-functions](terminology.md#l-function).
- [YouTube video companions](media/video_library.md), with concept links in the main guide and 3Blue1Brown preferred for the fundamentals.
- [DeepWiki page map](deepwiki_map.md) and [generation configuration](../.devin/wiki.json).
- [Source map](source_map.md) for all branches and 46 curated entry points.
- [Detailed notes](detailed_notes.md) for additional hypotheses, source links, and proof architecture.
- [Executed notebook](examples.ipynb) for 13 computational lessons with saved outputs.
- [examples.py](examples.py) for the same teaching models using only the Python standard library.
- [Proof explorer](https://yepher.github.io/gln/proof_explorer.html), a web page for following four proofs step by step in plain words and opening the Lean files underneath. Its source is [proof_explorer.html](proof_explorer.html), and the online copy is published from the `gh-pages` branch.
- [Interactive Frobenius visualization](frobenius-scales.html) for exploring primes and eigenvalue normalization.
- [MathProofBound](https://github.com/yepher/MathProofBound), a companion Mac app for trying the point counts, exceptional primes, and mirror test without writing code.
- [Repository inventory](repository_inventory.json) and [compressed file catalogue](source_catalogue.csv.gz) for the complete structural scan.
- [Verification](verification.json) for confirmation that all 129,503 original non-Git files match their starting hashes.

Run the examples from this directory:

```sh
python3 examples.py
```

The example program reads no original repository files and writes no files unless an optional `--json PATH` is supplied. All notebook code cells were executed successfully. The examples are newly created educational models, not numerical proofs or extracted implementations of the advanced Lean theorems.

The teaching figures are provided as PNG and SVG under `figures/`. To regenerate them, install NumPy and Matplotlib in an environment of your choice, then run `python3 make_figures.py`. The notebook and examples themselves need neither package. The pictures in `figures/app/` are PNG only and come from [MathProofBound](https://github.com/yepher/MathProofBound), a companion Mac app, so that script does not regenerate them.

The interactive visualization loads its chart library from the network. Its editable source is saved alongside it as `frobenius-scales.fragment.html`.

Source citations are relative links into this repository, so they work on GitHub and in any local checkout. If you copy this folder elsewhere on its own, its internal links and figures still work, but the source links need the rest of the repository beside it.

Scope: the complete source tree was inventoried and machine-scanned; selected definitions, proofs, statements, and assemblies across every major branch were closely read. This is an understanding-first synthesis accepting the mathematics, not a line-by-line audit or a Lean build verification.
