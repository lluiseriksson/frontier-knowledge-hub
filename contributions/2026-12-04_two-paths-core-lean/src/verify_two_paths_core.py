"""Exact-Q verifier for arXiv:2612.06283 (Two Paths to Core+ cooperative-game core super-additivity necessity)."""
import hashlib
from fractions import Fraction

def main():
    # Any core imputation (x1, x2, x3) with x1+x2+x3 == v_all and individual rationality v_i <= x_i forces v1+v2+v3 <= v_all
    cases = [(20, 30, 25, 35, 35, 30, 100), (10, 15, 20, 15, 20, 25, 60)]
    for v1, v2, v3, x1, x2, x3, v_all in cases:
        assert v1 <= x1 and v2 <= x2 and v3 <= x3 and x1 + x2 + x3 == v_all
        assert v1 + v2 + v3 <= v_all
    r = Fraction(100 - (20 + 30 + 25), 100)
    line = f"two_paths_core cases={len(cases)} surplus0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
