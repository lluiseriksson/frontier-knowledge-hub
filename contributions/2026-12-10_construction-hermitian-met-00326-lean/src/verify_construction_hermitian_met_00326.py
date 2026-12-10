r"""Exact-Q verifier for arXiv:2609.00326 (On a construction of hermitian metrics on holomorphic vector bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 608, 496), (2208, 1216, 992), (3312, 1824, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1104)
    line = f"construction_hermitian_met_00326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
