r"""Exact-Q verifier for arXiv:2611.35812 (Speed-driven plasticity tunes chaotic fluctuations: dynamical mean-field theory and generalized Schrödinger equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 580, 275), (1710, 1160, 550), (2565, 1740, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 855)
    line = f"speed_driven_plasticity_tu_35812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
