"""Exact-Q verifier for arXiv:2612.01339 (Retrieval fairness vs generation fairness divergence)."""
import hashlib
from fractions import Fraction

def main():
    # Equal retrieval exposure (1/2, 1/2), unequal generation citation rates (4/5, 1/5)
    r1, r2 = Fraction(1, 2), Fraction(1, 2)
    c1, c2 = Fraction(4, 5), Fraction(1, 5)
    ret_gap = abs(r1 - r2)
    g1 = (r1 * c1) / (r1 * c1 + r2 * c2)
    g2 = (r2 * c2) / (r1 * c1 + r2 * c2)
    gen_gap = abs(g1 - g2)
    assert ret_gap == 0 and gen_gap == Fraction(3, 5) > 0
    line = f"ret_gap={ret_gap} g1={g1} g2={g2} gen_gap={gen_gap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
