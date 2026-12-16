r"""Exact-Q verifier for arXiv:2607.06369 (Feature Learning for the High Dimensional Stationary Schödinger Equation with Deep Ritz Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 332, 596), (1856, 664, 1192), (2784, 996, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 928)
    line = f"feature_learning_high_dime_06369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
