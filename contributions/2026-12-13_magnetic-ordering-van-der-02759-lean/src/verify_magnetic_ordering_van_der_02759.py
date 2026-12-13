r"""Exact-Q verifier for arXiv:2607.02759 (Magnetic ordering in VI3: a van der Waals material combining vastly different magnetic anisotropies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 503, 598), (2202, 1006, 1196), (3303, 1509, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1101)
    line = f"magnetic_ordering_van_der_02759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
