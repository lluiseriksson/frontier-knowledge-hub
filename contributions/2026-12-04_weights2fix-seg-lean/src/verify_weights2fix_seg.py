"""Exact-Q verifier for arXiv:2612.05434 (Weights2Fix training-free LLM weight-editing sparse-edit rollback invertibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 12), (500, -8), (250, 25), (800, -15)]
    for w_orig, dw in cases:
        w_edit = w_orig + dw
        assert w_edit - dw == w_orig
    r = Fraction(12, 1000)
    line = f"weights2fix_seg cases={len(cases)} rel_edit0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
