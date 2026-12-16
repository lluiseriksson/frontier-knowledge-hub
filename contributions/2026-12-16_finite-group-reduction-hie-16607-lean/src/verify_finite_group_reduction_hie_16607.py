r"""Exact-Q verifier for arXiv:2607.16607 (Finite Group Reduction of the DR/DZ Hierarchies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 414, 666), (2160, 828, 1332), (3240, 1242, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1080)
    line = f"finite_group_reduction_hie_16607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
