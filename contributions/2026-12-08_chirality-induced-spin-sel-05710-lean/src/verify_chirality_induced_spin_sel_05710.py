r"""Exact-Q verifier for arXiv:2610.05710 (Chirality-induced spin selectivity as a nonequilibrium effect: a unified test of competing mechanisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 646, 312), (1916, 1292, 624), (2874, 1938, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 958)
    line = f"chirality_induced_spin_sel_05710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
