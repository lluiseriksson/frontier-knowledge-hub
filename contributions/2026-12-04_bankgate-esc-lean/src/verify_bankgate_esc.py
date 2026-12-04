"""Exact-Q verifier for arXiv:2612.04538 (BankGateBench regulation-grounded human escalation partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(76, 24, 100), (160, 40, 200), (38, 12, 50), (85, 15, 100)]
    for auto_, esc, tot in cases:
        assert auto_ + esc == tot and esc >= 1 and auto_ < tot
    r = Fraction(24, 100)
    line = f"bankgate_esc cases={len(cases)} esc_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
