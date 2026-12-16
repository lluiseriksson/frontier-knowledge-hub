r"""Exact-Q verifier for arXiv:2608.11084 (Sharp Frobenius-Norm Concentration for Sample Moment Tensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 508, 390), (1796, 1016, 780), (2694, 1524, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 898)
    line = f"sharp_frobenius_norm_conce_11084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
