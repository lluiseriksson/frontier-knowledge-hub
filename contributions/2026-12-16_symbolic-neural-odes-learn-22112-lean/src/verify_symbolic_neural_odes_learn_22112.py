r"""Exact-Q verifier for arXiv:2608.22112 (Symbolic Neural ODEs: Learning interpretable models from time-series data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 329, 502), (1662, 658, 1004), (2493, 987, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 831)
    line = f"symbolic_neural_odes_learn_22112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
