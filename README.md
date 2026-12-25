# The 1 mod k chromatic index of d-degenerate graphs in Lean 4

A machine-checked proof, in Lean 4 with Mathlib, of the two theorems of

> L. Abreu, P. G. Almeida, R. C. P. Carvalho and X. Yang, *The 1 mod k chromatic index of d-degenerate graphs*,
> [arXiv:2612.35798](https://arxiv.org/abs/2612.35798) (December 2026).

A *1 mod k edge colouring* of a graph is a colouring of its edges in which, at every vertex, each colour is used
either not at all or a number of times congruent to one modulo `k`. The theorem says that for `k ≥ 2` and `d ≥ 1`
every finite simple `d`-degenerate graph has such a colouring with `k + 2d - 2` colours.

![The graph G_k for k = 3 with a valid colouring in 5 colours](picture/Gk-k3.png)

*The paper's example graph for `k = 3`, with a valid colouring in `k + 2 = 5` colours: at every vertex each
colour appears 0, 1 or 4 times. The second theorem says 4 colours are never enough for this graph. The picture
and its colouring were produced by `picture/make_picture.py` (a solver search, separate from the Lean proof).*

The Lean statement, in `ModK/Main.lean`:

```lean
def IsDegenerate (G : SimpleGraph V) [DecidableRel G.Adj] (d : ℕ) : Prop :=
  ∀ S : Finset V, S.Nonempty → ∃ v ∈ S, (S.filter (fun u => G.Adj v u)).card ≤ d

theorem modk_chromatic_index_degenerate (G : SimpleGraph V) [DecidableRel G.Adj] (k d : ℕ)
    (hk : 2 ≤ k) (hd : 1 ≤ d) (hG : IsDegenerate G d) :
    ∃ c : Sym2 V → Fin (k + 2 * d - 2), ∀ v a,
      (univ.filter (fun u => G.Adj v u ∧ c s(v, u) = a)).card = 0 ∨
      (univ.filter (fun u => G.Adj v u ∧ c s(v, u) = a)).card % k = 1
```

Here `V` is a finite type of vertices, and `c` gives a colour to every unordered pair; only its values on edges
matter.

The second theorem says the bound cannot be improved for `d = 2`: for every `k ≥ 3` there is a 2-degenerate graph
with no such colouring using `k + 1` colours. In `ModK/Sharp.lean`:

```lean
theorem modk_sharp (k : ℕ) (hk : 3 ≤ k) :
    ∃ (V : Type) (_ : Fintype V) (_ : DecidableEq V) (G : SimpleGraph V)
      (_ : DecidableRel G.Adj), IsDegenerate G 2 ∧
      ¬ ∃ c : Sym2 V → Fin (k + 1), ∀ v a,
        (univ.filter (fun u => G.Adj v u ∧ c s(v, u) = a)).card = 0 ∨
        (univ.filter (fun u => G.Adj v u ∧ c s(v, u) = a)).card % k = 1
```

The graph used is the paper's graph `G_k` (`ModK.Gk`). The same file states the result directly for that graph
(`ModK.Gk_no_colouring`), proves it is 2-degenerate (`ModK.Gk_degenerate`) and has `7k - 3` vertices
(`ModK.card_vert`).

## Credit and status

- **The mathematics is not ours.** The theorem and its proof are due to Abreu, Almeida, Carvalho and Yang
  (arXiv:2612.35798). This repository only translates their arguments into Lean: the weighted list lemma
  (Lemma 1), the star lemma (Lemma 2), processing the vertices in reverse degeneracy order, and the graph `G_k`
  with its colour-counting argument.
- **Not covered, so Theorem 2 is formalized in a weaker form than the paper states it:** the paper says `G_k` is
  outerplanar and has `7k + 6` edges. Here `G_k` is proved 2-degenerate (weaker than outerplanar), with `7k - 3`
  vertices, maximum degree at most `k + 2`, a colouring with `k + 2` colours and none with `k + 1`. Outerplanarity
  is not in Mathlib and is not formalized; the edge count is not proved in Lean (the picture script checks it for
  `k = 3, 4, 5` only). The chromatic index is not defined as a minimum; all results are stated directly in terms
  of colourings.
- **The Lean proof was written by an AI agent** (Anthropic's Claude Fable 5.2) on 25 December 2026.
  **No human mathematician has reviewed it.** What is checked is exactly what Lean checks: the statement above
  follows from Mathlib's definitions. Whether that statement matches the paper is for the reader to judge.
- **Earlier Lean work.** We found no earlier Lean proof of these theorems as of 25 December 2026 (GitHub content
  search only). The project [rainwangphy/aftd](https://github.com/rainwangphy/aftd) contains Lean definitions
  taken from this paper (degenerate graphs, 1 mod k edge colourings, the modular chromatic index); this
  repository does not use that code.

## Statement check by a second AI (not a human review)

On 25 December 2026 a separate AI agent (Claude Fable 5.2), given only the paper and the Lean files, compared
every definition and both final statements with the paper. It did not check the proofs (Lean does that). Its
findings: the definition of the colouring condition, the definition of degenerate, the statement of Theorem 1 and
the graph `G_k` (all eleven edge types per lobe, pendant counts, degrees) match the paper; nothing is true for a
vacuous reason. Theorem 2 is stated in a weaker form than in the paper (see "Not covered" above). After that
check, the direct statement about `G_k`, the vertex count, the maximum degree bound, the combined statement
`Gk_index_eq` and the paper's remarks (`star_sharp`, `weighted_sharp`) were added; those later additions were not
re-read by the second agent. This is an AI check and can be wrong.

## Contents

| File | Lines | Content |
|---|---|---|
| `ModK/Lists.lean` | 334 | The matching step (Hall's theorem), the weighted list lemma (paper Lemma 1), the star lemma (paper Lemma 2) |
| `ModK/Main.lean` | 230 | The vertex-by-vertex colouring argument, the degeneracy order, and Theorem 1 |
| `ModK/Sharp.lean` | 368 | The graph `G_k`, its 2-degeneracy and vertex count, the lobe argument, and Theorem 2 |
| `ModK/Extras.lean` | 170 | Maximum degree of `G_k`; `G_k` needs exactly `k + 2` colours (`Gk_index_eq`); the star `K_{1,k}` needs exactly `k` colours (`star_sharp`, sharpness for `d = 1`); Remark 1 of the paper (`weighted_sharp`) |
| `picture/` | | The picture above and the script that makes it. The script also confirms by solver, for `k = 3, 4, 5`, that `G_k` has `7k - 3` vertices, `7k + 6` edges, a colouring with `k + 2` colours and none with `k + 1` |

Where the formal proof departs from the paper's presentation:

- The star lemma is proved by a single induction on the number of uncoloured edges with three cases (fewer than
  `d` colours used so far; some used colour available on at least `k` edges; neither), instead of two greedy
  phases. The precoloured edges enter only through the set of their colours.
- The weighted list lemma is proved by induction on the number of lists, which removes the separate base case.

## Verification

- Lean `v4.36.0`, Mathlib `v4.36.0` (pinned in `lean-toolchain` and `lake-manifest.json`).
- No `sorry`. `#print axioms` on `ModK.modk_chromatic_index_degenerate`, `ModK.modk_sharp`, `ModK.Gk_index_eq`,
  `ModK.star_sharp` and `ModK.weighted_sharp` reports only
  `propext`, `Classical.choice`, `Quot.sound`.

To check it yourself:

```sh
lake exe cache get
lake build
```

## License

Apache 2.0, see `LICENSE`.
