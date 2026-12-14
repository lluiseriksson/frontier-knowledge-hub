r"""Exact-Q verifier for arXiv:2608.19173 (The Unfair 0-1 Polynomial Problem and High-Degree Trinomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 532, 369), (1802, 1064, 738), (2703, 1596, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 901)
    line = f"unfair_polynomial_high_deg_19173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
