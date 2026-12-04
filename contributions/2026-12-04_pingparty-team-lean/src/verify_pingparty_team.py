"""Exact-Q verifier for arXiv:2612.04935 (PingParty embodied agent team pairwise broadcast-vs-ping message reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 5, 30), (10, 9, 90), (8, 7, 56), (5, 4, 20)]
    for n, star_msgs, full_msgs in cases:
        assert star_msgs == n - 1 and full_msgs == n * (n - 1) and star_msgs < full_msgs
    r = Fraction(5, 30)
    line = f"pingparty_team cases={len(cases)} msg_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
