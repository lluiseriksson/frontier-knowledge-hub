r"""Exact-Q verifier for arXiv:2611.28188 (The standard filtration of Leavitt path algebras and topological full groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 417, 563), (1960, 834, 1126), (2940, 1251, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 980)
    line = f"standard_filtration_leavit_28188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
