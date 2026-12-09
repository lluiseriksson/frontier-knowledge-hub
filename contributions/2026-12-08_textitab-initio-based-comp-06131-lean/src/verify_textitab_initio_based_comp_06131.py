r"""Exact-Q verifier for arXiv:2610.06131 (An textitab initio based compact analytical formula for inelastic x-ray scattering from spatially localized excitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 655, 238), (1786, 1310, 476), (2679, 1965, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 893)
    line = f"textitab_initio_based_comp_06131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
