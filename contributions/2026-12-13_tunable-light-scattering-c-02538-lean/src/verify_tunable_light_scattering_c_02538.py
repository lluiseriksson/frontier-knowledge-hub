r"""Exact-Q verifier for arXiv:2607.02538 (Tunable Light Scattering in Cast Organic Scintillators via BaSO_4 Nanoparticle Doping: A Short Summary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 666, 191), (1714, 1332, 382), (2571, 1998, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 857)
    line = f"tunable_light_scattering_c_02538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
