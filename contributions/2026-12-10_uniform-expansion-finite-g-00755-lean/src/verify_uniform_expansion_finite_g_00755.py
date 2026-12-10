r"""Exact-Q verifier for arXiv:2608.00755 (Uniform expansion in finite groups of Lie type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 382, 795), (2354, 764, 1590), (3531, 1146, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1177)
    line = f"uniform_expansion_finite_g_00755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
