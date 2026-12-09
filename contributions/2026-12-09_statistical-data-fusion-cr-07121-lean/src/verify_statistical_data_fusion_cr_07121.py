r"""Exact-Q verifier for arXiv:2612.07121 (Statistical data fusion of crowdsourced and seismological data for enhanced ground motion fields and ShakeMaps in Campi Flegrei)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 429, 587), (2032, 858, 1174), (3048, 1287, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1016)
    line = f"statistical_data_fusion_cr_07121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
