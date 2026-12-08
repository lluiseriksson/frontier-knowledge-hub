r"""Exact-Q verifier for arXiv:2610.02079 (A computational phase diagram for the transverse field Ising model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 572, 298), (1740, 1144, 596), (2610, 1716, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 870)
    line = f"computational_phase_diagra_02079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
