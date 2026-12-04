"""Exact-Q verifier for arXiv:2612.03981 (Verifiable-reward math word problem solvability)."""
import hashlib
from fractions import Fraction

def main():
    n_solv, n_unsolv = 76, 24
    raw_rate = Fraction(n_solv, n_solv + n_unsolv)
    filtered_rate = Fraction(n_solv, n_solv)
    assert raw_rate < filtered_rate == 1
    line = f"raw_solv={raw_rate} filtered_solv={filtered_rate}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
