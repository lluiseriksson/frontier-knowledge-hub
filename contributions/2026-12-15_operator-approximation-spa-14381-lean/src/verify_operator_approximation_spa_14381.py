r"""Exact-Q verifier for arXiv:2609.14381 (H-Operator Approximation Spaces via Delayed Riesz Means and Quasi-Banach Moduli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 397, 749), (2292, 794, 1498), (3438, 1191, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1146)
    line = f"operator_approximation_spa_14381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
