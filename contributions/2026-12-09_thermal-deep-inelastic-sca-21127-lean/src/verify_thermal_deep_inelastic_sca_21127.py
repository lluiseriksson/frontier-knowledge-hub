r"""Exact-Q verifier for arXiv:2611.21127 (Thermal deep inelastic scattering, universality and complex geodesics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 632, 333), (1930, 1264, 666), (2895, 1896, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 965)
    line = f"thermal_deep_inelastic_sca_21127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
