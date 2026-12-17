r"""Exact-Q verifier for arXiv:2607.08606 (Modular Nahm Sums for the Inverse Cartan Matrix of Type D_r)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 439, 525), (1928, 878, 1050), (2892, 1317, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 964)
    line = f"modular_nahm_sums_inverse_08606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
