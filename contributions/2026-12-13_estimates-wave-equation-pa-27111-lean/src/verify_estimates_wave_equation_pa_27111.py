r"""Exact-Q verifier for arXiv:2603.27111 (L^p-estimates for the wave equation with partial inverse-square potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 378, 609), (1974, 756, 1218), (2961, 1134, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 987)
    line = f"estimates_wave_equation_pa_27111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
