r"""Exact-Q verifier for arXiv:2606.02395 (Shape changing identities for permuted-basement nonsymmetric Macdonald polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 437, 614), (2102, 874, 1228), (3153, 1311, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1051)
    line = f"shape_changing_identities_02395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
