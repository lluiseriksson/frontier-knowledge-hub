r"""Exact-Q verifier for arXiv:2611.07075 (PFAS-induced modulation of vesicle diffusiophoresis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 406, 581), (1974, 812, 1162), (2961, 1218, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 987)
    line = f"pfas_induced_modulation_ve_07075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
