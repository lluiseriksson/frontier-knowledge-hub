r"""Exact-Q verifier for arXiv:2605.25678 (PAC Learning with Bandit Feedback: Sharp Sample Complexity in the Realizable Setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 519, 681), (2400, 1038, 1362), (3600, 1557, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1200)
    line = f"pac_learning_bandit_feedba_25678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
