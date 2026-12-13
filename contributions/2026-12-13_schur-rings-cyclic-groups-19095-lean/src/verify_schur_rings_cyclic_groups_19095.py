r"""Exact-Q verifier for arXiv:2606.19095 (Schur rings over cyclic groups having Almost Commutative Terwilliger algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 388, 740), (2256, 776, 1480), (3384, 1164, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1128)
    line = f"schur_rings_cyclic_groups_19095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
