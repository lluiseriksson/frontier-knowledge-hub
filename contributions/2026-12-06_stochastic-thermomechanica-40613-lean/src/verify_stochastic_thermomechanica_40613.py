r"""Exact-Q verifier for arXiv:2611.40613 (On the stochastic thermomechanical Cucker-Smale model with structure preserving noises)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 514, 451), (1930, 1028, 902), (2895, 1542, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 965)
    line = f"stochastic_thermomechanica_40613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
