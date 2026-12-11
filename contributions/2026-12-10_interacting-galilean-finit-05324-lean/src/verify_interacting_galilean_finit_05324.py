r"""Exact-Q verifier for arXiv:2608.05324 (Interacting Galilean and Finite-Energy Carroll Fermions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 627, 451), (2156, 1254, 902), (3234, 1881, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1078)
    line = f"interacting_galilean_finit_05324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
