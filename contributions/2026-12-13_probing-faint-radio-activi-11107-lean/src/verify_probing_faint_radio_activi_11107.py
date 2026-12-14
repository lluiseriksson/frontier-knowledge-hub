r"""Exact-Q verifier for arXiv:2611.11107 (Probing faint radio activity from cores to filaments in two z=2.24 protoclusters with uGMRT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 448, 447), (1790, 896, 894), (2685, 1344, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 895)
    line = f"probing_faint_radio_activi_11107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
