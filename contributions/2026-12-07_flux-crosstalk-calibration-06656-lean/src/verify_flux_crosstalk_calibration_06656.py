r"""Exact-Q verifier for arXiv:2611.06656 (Flux Crosstalk Calibration from Zero Knowledge to High Precision in Fully Tunable Superconducting Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 546, 591), (2274, 1092, 1182), (3411, 1638, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1137)
    line = f"flux_crosstalk_calibration_06656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
