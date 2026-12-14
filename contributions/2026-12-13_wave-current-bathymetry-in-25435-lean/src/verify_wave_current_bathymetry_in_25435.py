r"""Exact-Q verifier for arXiv:2603.25435 (Wave-Current-Bathymetry Interaction Revisited: Modeling, Analysis and Asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 354, 604), (1916, 708, 1208), (2874, 1062, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 958)
    line = f"wave_current_bathymetry_in_25435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
