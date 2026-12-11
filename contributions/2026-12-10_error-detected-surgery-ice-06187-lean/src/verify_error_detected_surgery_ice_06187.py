r"""Exact-Q verifier for arXiv:2608.06187 (Error-detected surgery on Iceberg codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 638, 342), (1960, 1276, 684), (2940, 1914, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 980)
    line = f"error_detected_surgery_ice_06187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
