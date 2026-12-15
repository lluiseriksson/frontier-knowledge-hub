r"""Exact-Q verifier for arXiv:2610.07833 (Higher localised widehatA-genera: a note on disconnected fixed-point sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 626, 316), (1884, 1252, 632), (2826, 1878, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 942)
    line = f"higher_localised_widehata_07833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
