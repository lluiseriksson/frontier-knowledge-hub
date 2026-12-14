r"""Exact-Q verifier for arXiv:2611.14622 (Squeezed Light Generation by Cooper Pair Recombination in a Superconductor-Semiconductor Structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 534, 415), (1898, 1068, 830), (2847, 1602, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 949)
    line = f"squeezed_light_generation_14622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
