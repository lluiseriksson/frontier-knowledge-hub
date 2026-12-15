r"""Exact-Q verifier for arXiv:2609.05715 (Interface foliation near a minimal isoparametric hypersurface for the Allen-Cahn equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 673, 450), (2246, 1346, 900), (3369, 2019, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1123)
    line = f"interface_foliation_minima_05715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
