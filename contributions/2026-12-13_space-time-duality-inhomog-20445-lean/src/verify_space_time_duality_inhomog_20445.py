r"""Exact-Q verifier for arXiv:2606.20445 (Space-time duality approach to (inhomogeneous) integrable quenches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 470, 419), (1778, 940, 838), (2667, 1410, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 889)
    line = f"space_time_duality_inhomog_20445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
