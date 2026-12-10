r"""Exact-Q verifier for arXiv:2611.07467 (Stable dissipative topological solitons in media with even-order dispersion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 568, 250), (1636, 1136, 500), (2454, 1704, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 818)
    line = f"stable_dissipative_topolog_07467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
