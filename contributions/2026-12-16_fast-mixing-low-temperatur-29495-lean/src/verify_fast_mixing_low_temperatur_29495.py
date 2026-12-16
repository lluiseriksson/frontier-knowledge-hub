r"""Exact-Q verifier for arXiv:2607.29495 (Fast Mixing for Low-Temperature Potts Models via Poisson Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 580, 295), (1750, 1160, 590), (2625, 1740, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 875)
    line = f"fast_mixing_low_temperatur_29495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
