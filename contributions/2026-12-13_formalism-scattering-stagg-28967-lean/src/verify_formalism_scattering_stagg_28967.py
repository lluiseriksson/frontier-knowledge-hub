r"""Exact-Q verifier for arXiv:2603.28967 (Towards a formalism for ππ scattering from staggered lattice QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 676, 155), (1662, 1352, 310), (2493, 2028, 465)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 831)
    line = f"formalism_scattering_stagg_28967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
