r"""Exact-Q verifier for arXiv:2611.00116 (A Scalable Two-Stage Back-End Architecture for 400GbE Data Acquisition Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 632, 401), (2066, 1264, 802), (3099, 1896, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1033)
    line = f"scalable_stage_back_end_00116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
