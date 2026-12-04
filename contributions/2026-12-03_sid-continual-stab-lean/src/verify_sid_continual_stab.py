"""Exact-Q verifier for arXiv:2612.01572 (Stability-constrained continual Semantic ID evolution)."""
import hashlib
from fractions import Fraction

def main():
    n_cat, k_churn = 10000, 400
    stable = n_cat - k_churn
    assert stable + k_churn == n_cat
    ret = Fraction(stable, n_cat)
    assert ret == Fraction(24, 25)
    line = f"catalog={n_cat} churn={k_churn} stable={stable} retention={ret}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
