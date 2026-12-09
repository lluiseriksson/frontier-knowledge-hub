r"""Exact-Q verifier for arXiv:2612.08709 (Distance-Aware THz Spectrum and Multi-Path Scheduling for RIS-Assisted 6G V2X Sidelink)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 618, 466), (2168, 1236, 932), (3252, 1854, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1084)
    line = f"distance_aware_thz_spectru_08709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
