"""Exact-Q verifier for arXiv:2612.05445 (CrossDID proactive BFT committee 3f+1 Byzantine-quorum intersection bound)."""
import hashlib
from fractions import Fraction

def main():
    # For n = 3f + 1 committee with quorum q = 2f + 1, any two quorums intersect in >= f + 1 (>= 1 honest)
    for f in (1, 2, 3, 5, 10):
        n = 3 * f + 1
        q = 2 * f + 1
        assert 2 * q - n == f + 1 and f + 1 > f
    r = Fraction(2 * 3 + 1, 3 * 3 + 1)
    line = f"crossdid_proact cases=5 quorum_frac3={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
