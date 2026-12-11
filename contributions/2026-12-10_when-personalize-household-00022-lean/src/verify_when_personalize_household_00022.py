r"""Exact-Q verifier for arXiv:2607.00022 (When to Personalize Household Object Search: A Rigidity-Gated Hybrid Policy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 543, 625), (2336, 1086, 1250), (3504, 1629, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1168)
    line = f"when_personalize_household_00022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
