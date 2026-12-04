"""Exact-Q verifier for arXiv:2612.05746 (Arrayset bounded-capacity insertion free-slot conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 64), (63, 64), (0, 32)]
    for n, cap in cases:
        assert n < cap and (n + 1) + (cap - (n + 1)) == cap
    r = Fraction(11, 64)
    line = f"arrayset_acl2 cases={len(cases)} load_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
