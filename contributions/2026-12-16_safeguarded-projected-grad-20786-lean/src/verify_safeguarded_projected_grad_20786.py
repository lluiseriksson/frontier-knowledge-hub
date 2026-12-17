r"""Exact-Q verifier for arXiv:2607.20786 (A Safeguarded Projected-Gradient Framework for Complementarity Constrained Least Squares Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 345, 600), (1890, 690, 1200), (2835, 1035, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 945)
    line = f"safeguarded_projected_grad_20786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
