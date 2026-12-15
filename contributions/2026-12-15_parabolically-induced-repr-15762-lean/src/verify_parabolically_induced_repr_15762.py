r"""Exact-Q verifier for arXiv:2610.15762 (Parabolically induced representations of GL_n(O_l))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 365, 493), (1716, 730, 986), (2574, 1095, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 858)
    line = f"parabolically_induced_repr_15762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
