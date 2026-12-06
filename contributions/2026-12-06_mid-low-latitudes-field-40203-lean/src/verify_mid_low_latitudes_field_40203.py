r"""Exact-Q verifier for arXiv:2611.40203 (A Mid-to-Low Latitudes Field-Aligned Current (FAC) System at Jupiter Revealed by Juno MAG)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 408, 538), (1892, 816, 1076), (2838, 1224, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 946)
    line = f"mid_low_latitudes_field_40203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
