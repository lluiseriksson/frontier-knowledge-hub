"""Exact-Q verifier for arXiv:2612.00962 (DecideSQL probabilistic semantic aggregation bounds)."""
import hashlib
from fractions import Fraction

def main():
    probs = [Fraction(9, 10), Fraction(3, 5), Fraction(1, 2), Fraction(1, 5)]
    exp_cnt = sum(probs)
    var_cnt = sum(p * (1 - p) for p in probs)
    assert Fraction(0, 1) <= exp_cnt <= len(probs)
    assert var_cnt <= Fraction(len(probs), 4)
    line = f"n={len(probs)} E_cnt={exp_cnt} Var_cnt={var_cnt} max_var={Fraction(len(probs), 4)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
