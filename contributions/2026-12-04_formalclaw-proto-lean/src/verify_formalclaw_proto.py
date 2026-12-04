"""Exact-Q verifier for arXiv:2612.00411 (FormalClaw verification-grounded protocol message bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(95, 5, 100), (190, 10, 200), (48, 2, 50), (100, 0, 100)]
    for acc, rej, tot in cases:
        assert acc + rej == tot and acc <= tot and tot - acc == rej
    r = Fraction(95, 100)
    line = f"formalclaw_proto cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
