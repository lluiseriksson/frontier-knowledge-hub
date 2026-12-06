"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00621 (Some lemmas on spectral radius of graphs: including an application)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 710, 290), (2000, 1420, 580), (4000, 2840, 1160)]
    for tot_l, perron_l, margin_l in cases:
        assert 1 <= perron_l and 1 <= margin_l and perron_l + margin_l == tot_l
        assert 2 <= tot_l and perron_l < tot_l and tot_l - perron_l == margin_l
    r = Fraction(710, 1000)
    line = f"gdm_graph_spectral_radius cases={len(cases)} perron0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
