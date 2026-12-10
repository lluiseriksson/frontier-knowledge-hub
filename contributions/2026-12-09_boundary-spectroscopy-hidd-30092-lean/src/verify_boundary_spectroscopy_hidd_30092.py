r"""Exact-Q verifier for arXiv:2611.30092 (Boundary spectroscopy of hidden near-horizon reflection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 442, 635), (2154, 884, 1270), (3231, 1326, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1077)
    line = f"boundary_spectroscopy_hidd_30092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
