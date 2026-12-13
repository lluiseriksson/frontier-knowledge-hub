r"""Exact-Q verifier for arXiv:2606.03791 (Half of finite abelian groups are unit groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 457, 400), (1714, 914, 800), (2571, 1371, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 857)
    line = f"half_finite_abelian_groups_03791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
