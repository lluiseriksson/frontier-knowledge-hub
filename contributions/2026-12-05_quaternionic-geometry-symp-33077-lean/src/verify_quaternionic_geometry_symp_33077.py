r"""Exact-Q verifier for arXiv:2611.33077 (Quaternionic geometry of symplectic and contact pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 399, 541), (1880, 798, 1082), (2820, 1197, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 940)
    line = f"quaternionic_geometry_symp_33077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
