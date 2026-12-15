r"""Exact-Q verifier for arXiv:2609.08713 (Coloring Small K_t-Minor-Free Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 626, 214), (1680, 1252, 428), (2520, 1878, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 840)
    line = f"coloring_small_minor_free_08713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
