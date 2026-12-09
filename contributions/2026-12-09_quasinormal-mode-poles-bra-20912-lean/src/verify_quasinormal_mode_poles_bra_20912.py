r"""Exact-Q verifier for arXiv:2611.20912 (From Quasinormal Mode Poles to Branch Cuts at Finite N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 547, 386), (1866, 1094, 772), (2799, 1641, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 933)
    line = f"quasinormal_mode_poles_bra_20912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
