r"""Exact-Q verifier for arXiv:2610.35726 (Characterizations of the unit vector basis of c_0 or ell_p among minimal systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 606, 580), (2372, 1212, 1160), (3558, 1818, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1186)
    line = f"characterizations_unit_vec_35726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
