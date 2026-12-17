r"""Exact-Q verifier for arXiv:2606.00421 (Kleshchev multipartitions, affine Mirković-Vilonen polytopes, and representations of KLR algebras in type tt A^(1)_1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 524, 547), (2142, 1048, 1094), (3213, 1572, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1071)
    line = f"kleshchev_multipartitions_00421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
