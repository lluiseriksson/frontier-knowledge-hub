"""Exact-Q verifier for arXiv:2612.00548 (CityPedia amortized mask-grounded urban archive)."""
import hashlib
from fractions import Fraction

def main():
    f_enc, q_queries, m_match = 10000, 50, 500
    rescan = q_queries * f_enc
    indexed = f_enc + q_queries * m_match
    assert indexed < rescan
    speedup = Fraction(rescan, indexed)
    assert speedup > 14
    line = f"rescan={rescan} indexed={indexed} speedup={speedup}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
