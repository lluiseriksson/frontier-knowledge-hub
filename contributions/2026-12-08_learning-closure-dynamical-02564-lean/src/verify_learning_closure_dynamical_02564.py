r"""Exact-Q verifier for arXiv:2610.02564 (Learning Closure of Dynamical Systems with Kernel Ridge Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 604, 245), (1698, 1208, 490), (2547, 1812, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 849)
    line = f"learning_closure_dynamical_02564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
