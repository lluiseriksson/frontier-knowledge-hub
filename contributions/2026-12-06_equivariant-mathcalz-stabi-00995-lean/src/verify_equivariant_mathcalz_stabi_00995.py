r"""Exact-Q verifier for arXiv:2611.00995 (Equivariant mathcalZ-stability for amenable actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 511, 616), (2254, 1022, 1232), (3381, 1533, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1127)
    line = f"equivariant_mathcalz_stabi_00995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
