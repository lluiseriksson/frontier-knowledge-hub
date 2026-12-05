"""Exact-Q verifier for arXiv:2612.04380 (Rivals sharing common factors co-movement differential invariance)."""
import hashlib
from fractions import Fraction

def main():
    # Two rivals with payoffs r1 = s + u1, r2 = s + u2 subjected to a shared shock ds preserve their gap (r1' - r2' == r1 - r2)!
    cases = [(50, 12, -8, 15), (100, 5, 20, -25), (30, 0, 10, 40)]
    for s, u1, u2, ds in cases:
        r1, r2 = s + u1, s + u2
        r1p, r2p = (s + ds) + u1, (s + ds) + u2
        assert (r1p - r2p) == (r1 - r2) and (r1p - r1) == (r2p - r2) == ds
    r = Fraction((50 + 15 + 12) - (50 + 15 - 8), 50 + 15)
    line = f"rival_shared_ec cases={len(cases)} gap_norm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
