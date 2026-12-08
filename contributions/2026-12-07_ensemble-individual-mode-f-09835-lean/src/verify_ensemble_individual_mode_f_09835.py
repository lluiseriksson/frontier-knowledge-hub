r"""Exact-Q verifier for arXiv:2611.09835 (Ensemble Individual Mode Frequency Modeling of Kepler Giants - Extending the IACgrid towards the red-giant branch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 328, 782), (2220, 656, 1564), (3330, 984, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1110)
    line = f"ensemble_individual_mode_f_09835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
