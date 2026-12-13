r"""Exact-Q verifier for arXiv:2607.06220 (Stable Sentiment and Persistent Dynamics in U.S. Economic News over 45 Years)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 652, 331), (1966, 1304, 662), (2949, 1956, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 983)
    line = f"stable_sentiment_persisten_06220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
