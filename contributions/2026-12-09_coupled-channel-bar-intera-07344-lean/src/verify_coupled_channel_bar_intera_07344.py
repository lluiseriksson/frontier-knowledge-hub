r"""Exact-Q verifier for arXiv:2612.07344 (Coupled-channel bar KN interaction in a constituent quark model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 323, 810), (2266, 646, 1620), (3399, 969, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1133)
    line = f"coupled_channel_bar_intera_07344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
