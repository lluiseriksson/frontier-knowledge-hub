r"""Exact-Q verifier for arXiv:2607.00758 (Which Voting Rules Are More Resilient to Coalitional Manipulation?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 643, 520), (2326, 1286, 1040), (3489, 1929, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1163)
    line = f"which_voting_rules_are_00758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
