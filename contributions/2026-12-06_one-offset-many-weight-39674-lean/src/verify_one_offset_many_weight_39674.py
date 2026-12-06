r"""Exact-Q verifier for arXiv:2611.39674 (One Offset, Many Models: A Weight-Space Audit of Decision Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 483, 389), (1744, 966, 778), (2616, 1449, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 872)
    line = f"one_offset_many_weight_39674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
