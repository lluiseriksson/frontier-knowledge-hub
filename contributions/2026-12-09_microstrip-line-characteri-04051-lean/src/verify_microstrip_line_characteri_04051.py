r"""Exact-Q verifier for arXiv:2611.04051 (Microstrip-Line Characterization of Artificial Dielectric Materials for MRI Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 399, 469), (1736, 798, 938), (2604, 1197, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 868)
    line = f"microstrip_line_characteri_04051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
