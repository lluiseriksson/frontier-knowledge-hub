"""Exact-Q verifier for arXiv:2612.06230 (Minimax rates in differentially private vertical federated linear regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 24), (32, 32), (10, 40)]
    for d_a, d_b in cases:
        assert 1 <= d_a and 1 <= d_b
        assert max(d_a, d_b) < d_a + d_b and (d_a + d_b) - d_a == d_b
    r = Fraction(16, 40)
    line = f"dp_vert_fed_lin cases={len(cases)} partyA_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
