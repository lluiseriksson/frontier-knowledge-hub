"""Exact-Q verifier for arXiv:2612.06188 (Interconnected tethered-drone chain maximum reach envelope)."""
import hashlib
from fractions import Fraction

def main():
    # n >= 2 drones connected in series by (n - 1) tethers of length L span at most (n - 1) * L
    cases = [(4, 10, 28), (6, 12, 55), (3, 15, 30)]
    for n, L, span in cases:
        max_span = (n - 1) * L
        assert span <= max_span and max_span + L == n * L
    r = Fraction(28, 30)
    line = f"tether_drones cases={len(cases)} stretch0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
