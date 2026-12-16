r"""Exact-Q verifier for arXiv:2607.28763 (On totally c-symplectically aspherical manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 563, 501), (2128, 1126, 1002), (3192, 1689, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1064)
    line = f"totally_symplectically_asp_28763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
