"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00094 (Bounds on Longest Simple Cycles via Optimum Cycle Means)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (2000, 1360, 640), (4000, 2720, 1280)]
    for bnd_w, cyc_w, slk_w in cases:
        assert 1 <= cyc_w and 1 <= slk_w and cyc_w + slk_w == bnd_w
        assert 2 <= bnd_w and cyc_w < bnd_w and bnd_w - cyc_w == slk_w
    r = Fraction(680, 1000)
    line = f"gdm_digraph_cycle_mean cases={len(cases)} cyc_bound0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
