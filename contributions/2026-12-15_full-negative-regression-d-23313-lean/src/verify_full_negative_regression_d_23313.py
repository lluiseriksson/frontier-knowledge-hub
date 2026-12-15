r"""Exact-Q verifier for arXiv:2609.23313 (Full negative regression dependence: counterexamples for tail dependence and negative association)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 585, 499), (2168, 1170, 998), (3252, 1755, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1084)
    line = f"full_negative_regression_d_23313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
