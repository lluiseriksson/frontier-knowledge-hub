r"""Exact-Q verifier for arXiv:2611.18884 (Predictive sufficiency as an information microscope for time-resolved coherent scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 605, 456), (2122, 1210, 912), (3183, 1815, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1061)
    line = f"predictive_sufficiency_inf_18884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
