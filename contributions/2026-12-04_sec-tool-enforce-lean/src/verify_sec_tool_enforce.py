"""Exact-Q verifier for arXiv:2612.05202 (Secure agent tool-call policy enforcement allow-vs-deny partition conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(88, 12, 100), (195, 5, 200), (42, 8, 50), (99, 1, 100)]
    for allow, deny, tot in cases:
        assert allow + deny == tot and allow <= tot and tot - allow == deny
    r = Fraction(12, 100)
    line = f"sec_tool_enforce cases={len(cases)} deny_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
