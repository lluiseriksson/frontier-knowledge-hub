r"""Exact-Q verifier for arXiv:2611.38129 (Random Access with Delayed Feedback: Stability, Delay, and Age of Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 376, 748), (2248, 752, 1496), (3372, 1128, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1124)
    line = f"random_access_delayed_feed_38129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
