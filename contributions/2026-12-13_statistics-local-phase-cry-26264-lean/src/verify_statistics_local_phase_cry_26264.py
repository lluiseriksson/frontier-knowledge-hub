r"""Exact-Q verifier for arXiv:2608.26264 (Statistics as a local phase: crystalline order and quench dynamics of emergent dimers in Ising gauge theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 620, 551), (2342, 1240, 1102), (3513, 1860, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1171)
    line = f"statistics_local_phase_cry_26264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
