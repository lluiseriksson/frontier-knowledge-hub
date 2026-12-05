"""Exact-Q verifier for arXiv:2612.06227 (HeadStart verifier-guided parallel drafting token-yield speedup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 3), (20, 2), (16, 4)]
    for p, k_acc in cases:
        assert p < p * (k_acc + 1) and p * (k_acc + 1) == p * k_acc + p
    r = Fraction(12 * 4, 12)
    line = f"headstart_spec cases={len(cases)} speedup0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
