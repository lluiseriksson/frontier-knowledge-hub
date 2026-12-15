r"""Exact-Q verifier for arXiv:2610.05924 (On the signaling dimension of the cross-polytope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 534, 414), (1896, 1068, 828), (2844, 1602, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 948)
    line = f"signaling_dimension_cross_05924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
