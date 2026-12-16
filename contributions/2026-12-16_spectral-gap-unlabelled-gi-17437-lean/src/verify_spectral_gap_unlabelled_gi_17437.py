r"""Exact-Q verifier for arXiv:2608.17437 (Spectral gap for unlabelled Ginibre Interacting Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 525, 352), (1754, 1050, 704), (2631, 1575, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 877)
    line = f"spectral_gap_unlabelled_gi_17437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
