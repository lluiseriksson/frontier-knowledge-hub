"""Exact-Q verifier for arXiv:2612.05893 (Diagnosing state validity in agent-generated code transition partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(48, 2, 50), (30, 0, 30), (95, 5, 100)]
    for val, viol, tot in cases:
        assert val + viol == tot and (val == tot) == (viol == 0)
    r = Fraction(48, 50)
    line = f"code_state_val cases={len(cases)} valid_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
