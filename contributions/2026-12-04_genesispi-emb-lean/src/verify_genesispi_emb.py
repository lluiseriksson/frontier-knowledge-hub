"""Exact-Q verifier for arXiv:2612.05871 (GenesisPi multi-teacher embodied spatial distillation convex envelope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 30, 40, 82, 90, 76), (25, 50, 25, 70, 85, 80)]
    for w1, w2, w3, t1, t2, t3 in cases:
        W = w1 + w2 + w3
        ens = w1 * t1 + w2 * t2 + w3 * t3
        assert W * min(t1, t2, t3) <= ens <= W * max(t1, t2, t3)
    r = Fraction(30 * 82 + 30 * 90 + 40 * 76, 100)
    line = f"genesispi_emb cases={len(cases)} target0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
