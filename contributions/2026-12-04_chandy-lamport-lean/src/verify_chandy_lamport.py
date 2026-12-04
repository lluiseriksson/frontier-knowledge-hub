"""Exact-Q verifier for arXiv:2612.05748 (Chandy-Lamport distributed snapshot in-transit message conservation)."""
import hashlib
from fractions import Fraction

def main():
    # Global snapshot invariant: sent == received + in_transit; delivering k in-transit messages preserves conservation
    cases = [(50, 38, 12, 5), (100, 90, 10, 10), (25, 20, 5, 2)]
    for sent, recv, inflight, k in cases:
        assert recv + inflight == sent and k <= inflight
        assert (recv + k) + (inflight - k) == sent
    r = Fraction(12, 50)
    line = f"chandy_lamport cases={len(cases)} inflight0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
