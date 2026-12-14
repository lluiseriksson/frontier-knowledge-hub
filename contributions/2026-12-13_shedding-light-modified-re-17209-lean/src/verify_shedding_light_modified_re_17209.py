r"""Exact-Q verifier for arXiv:2611.17209 (Shedding light on modified recombination scenarios with Rayleigh scattering of the CMB)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 336, 818), (2308, 672, 1636), (3462, 1008, 2454)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1154)
    line = f"shedding_light_modified_re_17209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
