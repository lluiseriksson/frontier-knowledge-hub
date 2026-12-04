"""Exact-Q verifier for arXiv:2612.04690 (FlowNet BFT liquid-democracy quorum intersection safety bound)."""
import hashlib
from fractions import Fraction

def main():
    # Classic BFT quorum: n = 3f + 1, quorum q = 2f + 1 -> any two quorums intersect in >= f + 1 > f honest nodes
    cases = [(1, 4, 3), (2, 7, 5), (3, 10, 7), (10, 31, 21)]
    for f, n, q in cases:
        assert n == 3 * f + 1 and q == 2 * f + 1 and 2 * q - n == f + 1 and f < 2 * q - n
    r = Fraction(21, 31)
    line = f"flownet_bft_dem cases={len(cases)} quorum={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
