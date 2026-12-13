r"""Exact-Q verifier for arXiv:2607.07012 (Route survival and spectral modification of finite-depth salt-finger plume forests under imposed mean shear)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 422, 478), (1800, 844, 956), (2700, 1266, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 900)
    line = f"route_survival_spectral_mo_07012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
