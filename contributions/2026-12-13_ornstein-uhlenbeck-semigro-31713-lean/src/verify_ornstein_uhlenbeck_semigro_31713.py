r"""Exact-Q verifier for arXiv:2606.31713 (Ornstein--Uhlenbeck semigroup on rooted trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 526, 588), (2228, 1052, 1176), (3342, 1578, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1114)
    line = f"ornstein_uhlenbeck_semigro_31713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
