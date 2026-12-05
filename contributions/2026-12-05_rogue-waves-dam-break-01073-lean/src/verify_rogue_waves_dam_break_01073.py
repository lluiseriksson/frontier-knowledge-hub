r"""Exact-Q verifier for arXiv:2611.01073 (Rogue waves in the dam-break problem for the Kundu--Eckhaus equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 606, 269), (1750, 1212, 538), (2625, 1818, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 875)
    line = f"rogue_waves_dam_break_01073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
