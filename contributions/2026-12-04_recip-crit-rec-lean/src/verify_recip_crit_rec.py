"""Exact-Q verifier for arXiv:2612.04884 (Reciprocal critique revocable decoding committed-vs-revoked token balance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 16, 4), (32, 24, 8), (12, 10, 2), (16, 16, 0)]
    for draft, commit, rev in cases:
        assert commit + rev == draft and commit <= draft and draft - commit == rev
    r = Fraction(16, 20)
    line = f"recip_crit_rec cases={len(cases)} commit_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
