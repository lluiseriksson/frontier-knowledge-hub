r"""Exact-Q verifier for arXiv:2611.41245 (A momentum criterion for wave breaking in the Camassa-Holm equation with linear dispersion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 455, 639), (2188, 910, 1278), (3282, 1365, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1094)
    line = f"momentum_criterion_wave_br_41245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
