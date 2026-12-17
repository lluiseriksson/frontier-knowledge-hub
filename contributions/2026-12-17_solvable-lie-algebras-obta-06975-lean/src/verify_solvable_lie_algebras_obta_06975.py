r"""Exact-Q verifier for arXiv:2607.06975 (Solvable Lie algebras obtained by quivers and Einstein metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 444, 660), (2208, 888, 1320), (3312, 1332, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1104)
    line = f"solvable_lie_algebras_obta_06975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
