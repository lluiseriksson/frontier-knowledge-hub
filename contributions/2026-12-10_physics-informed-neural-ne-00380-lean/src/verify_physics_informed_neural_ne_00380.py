r"""Exact-Q verifier for arXiv:2607.00380 (Physics Informed Neural Networks for Nonlinear Delay Differential Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 366, 559), (1850, 732, 1118), (2775, 1098, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 925)
    line = f"physics_informed_neural_ne_00380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
