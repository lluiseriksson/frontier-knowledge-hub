"""Exact-Q verifier for arXiv:2612.05067 (QUBO-to-Ising binary-spin x = (1+s)/2 bijection exact integer identity)."""
import hashlib
from fractions import Fraction

def main():
    for s in (-1, 1):
        x = (1 + s) // 2
        assert 2 * x == 1 + s and x in (0, 1) and (2 * x - 1) == s
    r = Fraction(1, 2)
    line = f"qubo_fault_cim cases=2 spin_step={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
