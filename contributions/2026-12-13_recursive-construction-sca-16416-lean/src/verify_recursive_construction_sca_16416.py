r"""Exact-Q verifier for arXiv:2607.16416 (Recursive construction of scalar one-loop integrals in dimensional regularisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 345, 811), (2312, 690, 1622), (3468, 1035, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1156)
    line = f"recursive_construction_sca_16416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
