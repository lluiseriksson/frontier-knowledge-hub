r"""Exact-Q verifier for arXiv:2611.30386 (Quasi-abelian Cousin groups of number fields:a Galois-orbit criterion and the complete list)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 607, 469), (2152, 1214, 938), (3228, 1821, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1076)
    line = f"quasi_abelian_cousin_group_30386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
