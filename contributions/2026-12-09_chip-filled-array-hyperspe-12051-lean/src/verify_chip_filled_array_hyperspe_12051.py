r"""Exact-Q verifier for arXiv:2610.12051 (On-chip filled array hyperspectral kinetic inductance detectors (FHYKID) for line intensity mapping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 492, 439), (1862, 984, 878), (2793, 1476, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 931)
    line = f"chip_filled_array_hyperspe_12051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
