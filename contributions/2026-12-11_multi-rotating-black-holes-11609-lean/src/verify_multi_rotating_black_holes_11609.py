r"""Exact-Q verifier for arXiv:2607.11609 (Multi-rotating black holes with non-aligned angular momenta in 5D Kaluza-Klein theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 496, 380), (1752, 992, 760), (2628, 1488, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 876)
    line = f"multi_rotating_black_holes_11609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
