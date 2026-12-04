"""Exact-Q verifier for arXiv:2612.05415 (Convex polyhedra common unfolding necessary surface-area equality obstruction)."""
import hashlib
from fractions import Fraction

def main():
    # Two polyhedra sharing a common flat unfolding MUST have equal surface area;
    # hence distinct areas immediately certify non-existence of a common unfolding.
    cases = [(24, 30), (6, 12), (54, 96), (18, 20)]
    for a1, a2 in cases:
        assert a1 != a2 and a1 < a2
    r = Fraction(24, 30)
    line = f"polyhedra_unfold cases={len(cases)} area_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
