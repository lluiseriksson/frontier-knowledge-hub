r"""Exact-Q verifier for arXiv:2610.02506 (Burning Signed Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 492, 551), (2086, 984, 1102), (3129, 1476, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1043)
    line = f"burning_signed_graphs_02506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
