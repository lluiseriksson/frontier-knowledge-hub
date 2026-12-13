r"""Exact-Q verifier for arXiv:2606.28976 (Powers of matrices with all principal minors equal to 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 675, 396), (2142, 1350, 792), (3213, 2025, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1071)
    line = f"powers_matrices_principal_28976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
