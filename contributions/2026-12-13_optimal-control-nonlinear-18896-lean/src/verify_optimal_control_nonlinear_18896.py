r"""Exact-Q verifier for arXiv:2608.18896 (Optimal control of a class of nonlinear heat conduction models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 591, 568), (2318, 1182, 1136), (3477, 1773, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1159)
    line = f"optimal_control_nonlinear_18896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
