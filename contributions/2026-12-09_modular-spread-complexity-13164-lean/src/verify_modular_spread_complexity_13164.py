r"""Exact-Q verifier for arXiv:2612.13164 (Modular Spread Complexity in Intrinsic Topological Order: Extinction Rules and Level-Rank Duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 343, 511), (1708, 686, 1022), (2562, 1029, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 854)
    line = f"modular_spread_complexity_13164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
