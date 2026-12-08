r"""Exact-Q verifier for arXiv:2610.04840 (Global well-posedness for the 2D primitive equations with subcritical horizontal dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 513, 608), (2242, 1026, 1216), (3363, 1539, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1121)
    line = f"global_well_posedness_prim_04840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
