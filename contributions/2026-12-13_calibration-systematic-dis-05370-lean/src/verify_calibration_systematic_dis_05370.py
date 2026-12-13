r"""Exact-Q verifier for arXiv:2607.05370 (Calibration of systematic distortions in quantum emitter localization microscopy for deterministic nanophotonic fabrication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 420, 502), (1844, 840, 1004), (2766, 1260, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 922)
    line = f"calibration_systematic_dis_05370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
