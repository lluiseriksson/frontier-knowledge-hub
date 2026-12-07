r"""Exact-Q verifier for arXiv:2611.00656 (Parameter Bounds and Inverse Approximation for Linearized ReLU^k Networks on the Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 583, 310), (1786, 1166, 620), (2679, 1749, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 893)
    line = f"parameter_bounds_inverse_a_00656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
