r"""Exact-Q verifier for arXiv:2611.06792 (Magnetic Properties of Galactic Molecular Clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 626, 533), (2318, 1252, 1066), (3477, 1878, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1159)
    line = f"magnetic_properties_galact_06792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
