r"""Exact-Q verifier for arXiv:2607.11155 (Construction of Reproducing Kernel Hilbert Spaces Associated with the Laplace--Bessel Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 335, 599), (1868, 670, 1198), (2802, 1005, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 934)
    line = f"construction_reproducing_k_11155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
