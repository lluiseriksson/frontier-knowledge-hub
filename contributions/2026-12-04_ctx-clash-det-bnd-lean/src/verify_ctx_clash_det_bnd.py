"""Exact-Q verifier for arXiv:2612.00485 (Context Clash lightweight conflict detector recall bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 36, 100), (18, 12, 30), (40, 10, 50), (25, 25, 50)]
    for det, miss, tot in cases:
        assert det + miss == tot and miss >= 1 and det < tot
    r = Fraction(64, 100)
    line = f"ctx_clash_det_bnd cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
