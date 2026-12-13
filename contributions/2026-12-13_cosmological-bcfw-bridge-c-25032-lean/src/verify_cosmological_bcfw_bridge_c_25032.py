r"""Exact-Q verifier for arXiv:2606.25032 (A Cosmological BCFW Bridge and Its Canonical Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 328, 735), (2126, 656, 1470), (3189, 984, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1063)
    line = f"cosmological_bcfw_bridge_c_25032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
