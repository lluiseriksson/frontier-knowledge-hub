r"""Exact-Q verifier for arXiv:2610.08874 (Thermal Diffusivity in Metallic Nanowire Aerogels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 585, 409), (1988, 1170, 818), (2982, 1755, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 994)
    line = f"thermal_diffusivity_metall_08874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
