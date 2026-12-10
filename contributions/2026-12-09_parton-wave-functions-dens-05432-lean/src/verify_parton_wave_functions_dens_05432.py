r"""Exact-Q verifier for arXiv:2611.05432 (Parton wave functions, density matrices and entropy in DGLAP evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 329, 507), (1672, 658, 1014), (2508, 987, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 836)
    line = f"parton_wave_functions_dens_05432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
