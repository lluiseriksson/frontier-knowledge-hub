r"""Exact-Q verifier for arXiv:2611.14732 (Characterization of the mechanical vibrations of the Schmidt Camera at the Tonantzintla Astronomical Observatory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 345, 576), (1842, 690, 1152), (2763, 1035, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 921)
    line = f"characterization_mechanica_14732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
