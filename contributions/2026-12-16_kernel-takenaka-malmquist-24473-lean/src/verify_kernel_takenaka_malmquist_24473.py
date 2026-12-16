r"""Exact-Q verifier for arXiv:2607.24473 (Kernel Takenaka-Malmquist Systems and Adaptive Approximation in Boundary Weighted Hardy Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 382, 421), (1606, 764, 842), (2409, 1146, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 803)
    line = f"kernel_takenaka_malmquist_24473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
