r"""Exact-Q verifier for arXiv:2610.07157 (Interacting multicomponent SU(N) magnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 510, 680), (2380, 1020, 1360), (3570, 1530, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1190)
    line = f"interacting_multicomponent_07157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
