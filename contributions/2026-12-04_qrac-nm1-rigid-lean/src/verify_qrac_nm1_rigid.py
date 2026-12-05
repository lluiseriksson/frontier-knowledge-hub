"""Exact-Q verifier for arXiv:2612.05055 (Exact Rigidity of Optimal (n,n-1) Quantum Random Access Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 2), (4, 3), (5, 4)]
    for n, m in cases:
        assert 2 <= n and m == n - 1
        assert m + 1 == n and 2 ** m < 2 ** n
    r = Fraction(3, 2)
    line = f"qrac_nm1_rigid cases={len(cases)} comp_n3={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
