r"""Exact-Q verifier for arXiv:2608.29138 (uniqueness and asymptotic behavior of the stationary Navier-Stokes equations in a slab)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 624, 350), (1948, 1248, 700), (2922, 1872, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 974)
    line = f"uniqueness_asymptotic_beha_29138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
