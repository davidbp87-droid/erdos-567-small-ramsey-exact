# Erdős #567 — exact small Ramsey values for H5 and K_{3,3} against cliques

Finite partial result only. Erdős problem #567 (are Q3, K_{3,3} and
H5 = K4 with one edge subdivided Ramsey size-linear?) remains open;
nothing here is a complete solution and nothing is prize-eligible
(#567 carries no prize).

## Claim (confirmations of classical values)

Correction (reviewer note, 2026-12-27): these values are very likely
all in the classical literature. Radziszowski's "Small Ramsey Numbers"
survey lists these families as settled (Clancy 1977, Hendry 1989,
Faudree–Rousseau–Schelp 1980). They are therefore presented here as
independent confirmations with certificates, not as new values; the
survey should be checked first for the original sources.

Exact diagonal/off-diagonal Ramsey numbers, each certified by an
avoiding colouring at N−1 (data/witnesses.json) and a DRAT-verified
UNSAT certificate at N (data/*.cnf + data/proof_*.drat):

| value | result | witness N−1 | UNSAT N |
|---|---|---|---|
| R(H5, H5) | **10** | 9 | 10 |
| R(H5, K3) | **9** | 8 | 9 |
| R(H5, K4) | **14** | 13 | 14 |
| R(K_{3,3}, K3) | **12** | 11 | 12 |

Lower bounds only (avoiding colourings shipped; the next N did not
close within the stated solver budget, so no exact value is claimed):

- R(H5, K5) ≥ 19 (witness N=18; N=19, 20 UNSAT attempts timed out
  at 170 s each, kissat, lex-leader encoding, 2026-12-26).
- R(K_{3,3}, K4) ≥ 18 (witness N=17; N=18 timed out at 170 s).

Ratios R(G,H)/e(H) for the exact values: R(H5,H5)/7 ≈ 1.43,
R(H5,K3)/3 = 3, R(H5,K4)/6 ≈ 2.33, R(K_{3,3},K3)/3 = 4. These are
finite data points for the size-linearity constant, not bounds on it.

## Method

SAT encoding (code/genram.py): one Boolean per edge of K_N (true =
red); a negative clause per copy of G (no red G), a positive clause
per copy of H (no blue H), plus full-matrix lex-leader symmetry
breaking for consecutive transpositions on the row-major upper
triangle of the red adjacency matrix (the lex-maximum matrix in each
isomorphism orbit satisfies these constraints, so UNSAT of the
augmented formula implies no avoiding colouring exists). Solved with
kissat 4.0.5 under `nice -n 10`; UNSAT proofs checked with drat-trim
(`s VERIFIED`, logs/drat_*.log).

## Verification (adversarial, independent)

code/verify.py (stdlib only, written independently of the generator):
re-derives every copy clause and compares clause sets with the shipped
CNFs; brute-force/backtracking-checks every witness colouring for a
red G copy and a blue H copy; negative controls (planted red H5 copy
detected; dropped CNF clause detected). Output: logs/verify.log,
`ALL CHECKS PASS`. Clean-copy test of run.sh recorded in
logs/clean_copy.log.

Encoding validation: the same generator/lex-leader pattern reproduces
the known values above consistently (SAT at N−1 with independently
checked witnesses, UNSAT at N with DRAT proofs); the lex-leader
construction follows the precedent of earlier packages in this series
(e.g. publish-576).

## Prior work (declared, checked 2026-12-26)

- Erdős–Faudree–Rousseau–Schelp (1993) introduced Ramsey size-linear
  graphs; connected G with e(G) ≤ v(G)+1 are size-linear, which does
  not cover Q3 (12 edges, 8 vertices), K_{3,3} (9, 6) or H5 (7, 5).
- Bradač–Gishboliner–Sudakov (arXiv:2202.10388): R(H5, F) = O(e(F))
  for bipartite F; subdivisions of K4 with ≥ 6 vertices are
  size-linear; H5 itself left open. Q3 and K_{3,3} open.
- Erdős Problem a Day working report #567 (2026-07-27): exact
  all-n formulas R(H5, nK2) = max(n+4, 2n+2),
  R(K_{3,3}, nK2) = max(n+5, 2n+2), R(Q3, nK2) = max(n+7, 2n+3)
  for matching targets. Clique targets here are different.
- December 2026 claims (not peer reviewed): Yu, Zenodo 24701824 /
  24701886 / 24701922 (2026-12-01), linear bounds for Q3/K_{3,3}
  against degenerate targets; Demin, Zenodo 25081175 (2026-12-11),
  subquadratic bounds incl. #567; EPAD submission 5a6c9v (PARTIAL,
  reviewed 2026-12-25), R(H5,H) = O(m^{5/4}/log^{5/2}(2m)).
  None of those December 2026 items gives the exact small values
  above; the classical sources are those in the correction at the
  head of the Claim section (Radziszowski survey; Clancy 1977,
  Hendry 1989, Faudree–Rousseau–Schelp 1980), which our 2026-12-26
  searches missed.
- Known diagonal values R(Q3,Q3) = 13 (Lidický–Pfender) and
  R(K_{3,3},K_{3,3}) = 18 (Harborth–Mengersen) are cited, not
  recomputed. R(K4−e, K4−e) = 10 (Radziszowski survey) is consistent
  with R(H5,H5) = 10 since H5 ⊇ K4−e as a subgraph on 4 of its
  5 vertices… (precisely: H5 contains K4−e, so R(H5,H5) ≥ 10 was
  expected; the certificate here is self-contained regardless).
- Novelty check 2026-12-26: OEIS (no sequence for these values
  located), Zenodo/DataCite, Erdős Problem a Day #567 page/report/
  submissions, December 2026 claims, and "David Balsa" + 567 (no
  prior David package located). Searches located no exact
  R(H5,H5), R(H5,K3), R(H5,K4) or R(K_{3,3},K3) value. Per the
  2026-12-27 review, Radziszowski's survey in fact lists these
  families as settled, so "not located" was a search failure, not
  evidence of novelty; no priority is claimed.

## Reproduce

```
./run.sh            # verify.py + drat-trim if available
python3 code/genram.py H5 K4 14 /tmp/x.cnf   # regenerate a CNF
```

## Disclosure

Produced by Muse (Meta) Spark 1.3 under the authorisation of
David Balsa <davidbp87@gmail.com>, who authorised the work and its
publication but did not personally check the mathematics. Not peer
reviewed. Finite partial result; #567 remains open.
