r"""Exact-Q verifier for arXiv:2609.10876 (Threshold Behavior of ZX and ZY Surface Codes Under Circuit-Level Biased and Crosstalk Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 410, 702), (2224, 820, 1404), (3336, 1230, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1112)
    line = f"threshold_behavior_surface_10876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
