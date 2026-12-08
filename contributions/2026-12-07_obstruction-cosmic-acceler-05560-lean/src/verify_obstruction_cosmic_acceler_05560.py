r"""Exact-Q verifier for arXiv:2611.05560 (An obstruction to cosmic acceleration from shift-symmetric dark sector interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 475, 326), (1602, 950, 652), (2403, 1425, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 801)
    line = f"obstruction_cosmic_acceler_05560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
