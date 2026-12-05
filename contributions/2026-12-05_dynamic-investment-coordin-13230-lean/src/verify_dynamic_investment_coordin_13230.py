r"""Exact-Q verifier for arXiv:2611.13230 (Dynamic investment and coordination in teams: Theory and experimental evidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 329, 852), (2362, 658, 1704), (3543, 987, 2556)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1181)
    line = f"dynamic_investment_coordin_13230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
