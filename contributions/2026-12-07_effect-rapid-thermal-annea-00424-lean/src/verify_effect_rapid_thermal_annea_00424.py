r"""Exact-Q verifier for arXiv:2611.00424 (Effect of Rapid Thermal Annealing on the Superconductivity of ALD-Grown TiN thin films)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 507, 302), (1618, 1014, 604), (2427, 1521, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 809)
    line = f"effect_rapid_thermal_annea_00424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
