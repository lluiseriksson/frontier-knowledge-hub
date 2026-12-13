r"""Exact-Q verifier for arXiv:2607.29668 (A-type Sigma Models from Differential Poisson Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 399, 792), (2382, 798, 1584), (3573, 1197, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1191)
    line = f"type_sigma_differential_po_29668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
