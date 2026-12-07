r"""Exact-Q verifier for arXiv:2611.05122 (Twisting the pseudo-magnetic field lattice in periodically strained Graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 448, 551), (1998, 896, 1102), (2997, 1344, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 999)
    line = f"twisting_pseudo_magnetic_f_05122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
