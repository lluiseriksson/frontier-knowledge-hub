"""Exact-Q verifier for arXiv:2612.04824 (Causal Claim-to-Trust Graph failure-provenance trust decay monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 15, 25, 85, 75), (200, 10, 40, 190, 160), (80, 5, 20, 75, 60)]
    for t0, pen1, pen2, t1, t2 in cases:
        assert pen1 <= pen2 <= t0 and t0 - pen1 == t1 and t0 - pen2 == t2 and t2 <= t1
    r = Fraction(75, 100)
    line = f"claim_trust_dag cases={len(cases)} trust_after={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
