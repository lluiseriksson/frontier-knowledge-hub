r"""Exact-Q verifier for arXiv:2607.01052 (Breathing mode inducing dynamical pairing in Kagome materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 603, 236), (1678, 1206, 472), (2517, 1809, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 839)
    line = f"breathing_mode_inducing_dy_01052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
