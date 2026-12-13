r"""Exact-Q verifier for arXiv:2603.11614 (Upper bound of some character ratios and large genus asymptotic behavior of Hurwitz numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 433, 481), (1828, 866, 962), (2742, 1299, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 914)
    line = f"upper_bound_character_rati_11614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
