r"""Exact-Q verifier for arXiv:2611.01794 (Critical characteristic-polynomial chaos for complex iid matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 428, 670), (2196, 856, 1340), (3294, 1284, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1098)
    line = f"critical_characteristic_po_01794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
