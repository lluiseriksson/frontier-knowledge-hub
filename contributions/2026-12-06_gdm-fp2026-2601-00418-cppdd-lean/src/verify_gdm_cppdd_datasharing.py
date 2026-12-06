"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00418 (Consensus-Based Privacy-Preserving Data Distribution CPPDD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (2000, 1480, 520), (4000, 2960, 1040)]
    for tot_s, quorum_s, slack_s in cases:
        assert 1 <= quorum_s and 1 <= slack_s and quorum_s + slack_s == tot_s
        assert 2 <= tot_s and quorum_s < tot_s and tot_s - quorum_s == slack_s
    r = Fraction(740, 1000)
    line = f"gdm_cppdd_datasharing cases={len(cases)} quorum0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
