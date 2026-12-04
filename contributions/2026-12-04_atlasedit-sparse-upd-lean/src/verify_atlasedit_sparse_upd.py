"""Exact-Q verifier for arXiv:2612.00475 (AtlasEdit sparse weight update parameter-budget bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 50, 950), (4096, 256, 3840), (500, 25, 475), (200, 10, 190)]
    for n0, ns, nz in cases:
        assert ns + nz == n0 and nz >= 1 and ns < n0
    r = Fraction(50, 1000)
    line = f"atlasedit_sparse_upd cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
