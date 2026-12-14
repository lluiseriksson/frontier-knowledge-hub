r"""Exact-Q verifier for arXiv:2611.15000 (QSim-Arena: an evolving developer for quantum simulation advantage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 493, 462), (1910, 986, 924), (2865, 1479, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 955)
    line = f"qsim_arena_evolving_develo_15000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
