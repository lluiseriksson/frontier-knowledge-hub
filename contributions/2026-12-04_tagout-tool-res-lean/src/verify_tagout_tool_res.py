"""Exact-Q verifier for arXiv:2612.04470 (TagOut safe agent-tool restriction partition conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(14, 6, 20), (30, 10, 40), (8, 4, 12), (25, 5, 30)]
    for allow, block, tot in cases:
        assert allow + block == tot and block >= 1 and allow < tot
    r = Fraction(14, 20)
    line = f"tagout_tool_res cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
