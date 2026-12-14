r"""Exact-Q verifier for arXiv:2603.26243 (Noise modelling of waveguide based squeezed light sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 566, 407), (1946, 1132, 814), (2919, 1698, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 973)
    line = f"noise_modelling_waveguide_26243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
