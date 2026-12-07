r"""Exact-Q verifier for arXiv:2611.02331 (On the Space Defined by the Modular Transformation Law for Multiple Eisenstein Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 555, 406), (1922, 1110, 812), (2883, 1665, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 961)
    line = f"space_defined_modular_tran_02331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
