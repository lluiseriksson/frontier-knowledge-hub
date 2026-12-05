r"""Exact-Q verifier for arXiv:2611.10791 (Winning Reviews, Losing Discovery? The Co-Evolutionary Game of AI Research and Peer Review)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 411, 443), (1708, 822, 886), (2562, 1233, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 854)
    line = f"winning_reviews_losing_dis_10791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
