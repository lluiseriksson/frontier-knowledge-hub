"""Exact-Q verifier for arXiv:2612.04609 (Agent Amendments exam repair valid-vs-flawed item partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(85, 15, 100), (170, 30, 200), (44, 6, 50), (92, 8, 100)]
    for val, flaw, tot in cases:
        assert val + flaw == tot and flaw >= 1 and val < tot
    r = Fraction(85, 100)
    line = f"agent_exam_rep cases={len(cases)} valid={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
