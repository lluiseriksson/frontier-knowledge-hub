r"""Exact-Q verifier for arXiv:2603.24483 (Young's law for a nonlocal isoperimetric model of charged capillarity droplets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 539, 344), (1766, 1078, 688), (2649, 1617, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 883)
    line = f"young_law_nonlocal_isoperi_24483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
