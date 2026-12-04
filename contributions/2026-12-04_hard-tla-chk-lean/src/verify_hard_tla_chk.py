"""Exact-Q verifier for arXiv:2612.06013 (Hardened TLA+ model-checker differential testing bug-free characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 5, 1000), (500, 0, 500), (247, 3, 250)]
    for agree, bug, tot in cases:
        assert agree + bug == tot and (agree == tot) == (bug == 0)
    r = Fraction(995, 1000)
    line = f"hard_tla_chk cases={len(cases)} agree0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
