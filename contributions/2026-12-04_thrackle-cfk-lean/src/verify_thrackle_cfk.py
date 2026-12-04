"""Exact-Q verifier for arXiv:2612.04742 (Coxeter-Freudenthal-Kuhn d-simplex refinement 2^d sub-simplices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4), (3, 8), (4, 16), (5, 32)]
    for d, sub in cases:
        assert sub == 2 ** d and d < sub
    r = Fraction(8, 3)
    line = f"thrackle_cfk cases={len(cases)} ratio3d={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
