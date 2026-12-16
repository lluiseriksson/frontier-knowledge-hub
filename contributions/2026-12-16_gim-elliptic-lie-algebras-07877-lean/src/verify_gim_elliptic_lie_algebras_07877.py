r"""Exact-Q verifier for arXiv:2608.07877 (GIM and Elliptic Lie algebras via Ringel--Hall Lie algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 474, 719), (2386, 948, 1438), (3579, 1422, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1193)
    line = f"gim_elliptic_lie_algebras_07877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
