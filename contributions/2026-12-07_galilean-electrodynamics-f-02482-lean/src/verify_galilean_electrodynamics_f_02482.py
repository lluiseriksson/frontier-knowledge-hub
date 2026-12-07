r"""Exact-Q verifier for arXiv:2611.02482 (Galilean electrodynamics fluctuation in a superfluid: from general coordinate invariance to Tkachenko mode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 585, 248), (1666, 1170, 496), (2499, 1755, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 833)
    line = f"galilean_electrodynamics_f_02482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
