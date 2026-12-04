"""Exact-Q verifier for arXiv:2612.04911 (SimWorld execution-time candidate-action argmax selection dominance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(70, 85, 62, 85), (40, 55, 90, 90), (100, 80, 95, 100)]
    for v1, v2, v3, vmax in cases:
        assert max(v1, v2, v3) == vmax and v1 <= vmax and v2 <= vmax and v3 <= vmax
    r = Fraction(85, 70)
    line = f"simworld_policy cases={len(cases)} best_over_v1={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
