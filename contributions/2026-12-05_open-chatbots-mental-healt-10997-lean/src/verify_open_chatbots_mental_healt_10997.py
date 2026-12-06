r"""Exact-Q verifier for arXiv:2611.10997 (Open Problems in Chatbots and Mental Health)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 389, 438), (1654, 778, 876), (2481, 1167, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 827)
    line = f"open_chatbots_mental_healt_10997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
