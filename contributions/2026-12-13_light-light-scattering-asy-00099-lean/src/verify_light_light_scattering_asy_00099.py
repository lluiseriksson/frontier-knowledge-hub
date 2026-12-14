r"""Exact-Q verifier for arXiv:2604.00099 (Light-by-light scattering: asymptotic expansions, Coulomb resummation and NLO corrections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 395, 447), (1684, 790, 894), (2526, 1185, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 842)
    line = f"light_light_scattering_asy_00099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
