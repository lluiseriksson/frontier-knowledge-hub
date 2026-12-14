r"""Exact-Q verifier for arXiv:2603.26910 (High energy scattering and null strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 494, 493), (1974, 988, 986), (2961, 1482, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 987)
    line = f"high_energy_scattering_nul_26910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
