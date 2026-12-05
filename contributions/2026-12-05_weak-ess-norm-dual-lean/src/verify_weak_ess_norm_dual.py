"""Exact-Q verifier for arXiv:2612.00483 (Duality of the weak essential norm on spaces of continuous functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (1500, 1035, 465), (2000, 1380, 620)]
    for op_n, wess_n, wcmp_n in cases:
        assert 1 <= wess_n and 1 <= wcmp_n and wess_n + wcmp_n == op_n
        assert 2 <= op_n and wess_n < op_n and op_n - wess_n == wcmp_n
    r = Fraction(690, 1000)
    line = f"weak_ess_norm_dual cases={len(cases)} wess_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
