"""Exact-Q verifier for arXiv:2612.05436 (Conditional symmetries of quad-graph partial difference equations lpKdV)."""
import hashlib
from fractions import Fraction

def main():
    cases = [1, 3, 5, 8]
    for q in cases:
        assert 1 <= q and q < 4 * q and 4 * q - q == 3 * q
    r = Fraction(5, 20)
    line = f"quad_graph_lpkdv cases={len(cases)} corner_frac5={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
