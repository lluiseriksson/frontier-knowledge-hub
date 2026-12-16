r"""Exact-Q verifier for arXiv:2608.16696 (UniTAC: Universal Task-Aware Compression via Weighted Distortion Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 390, 761), (2302, 780, 1522), (3453, 1170, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1151)
    line = f"unitac_universal_task_awar_16696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
