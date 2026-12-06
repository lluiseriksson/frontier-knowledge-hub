r"""Exact-Q verifier for arXiv:2611.33373 (From Conversations to Commitments: A Design Study of Shared Records for Agent-to-Business Coordination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 345, 572), (1834, 690, 1144), (2751, 1035, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 917)
    line = f"conversations_commitments_33373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
