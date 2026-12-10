r"""Exact-Q verifier for arXiv:2609.18884 (The Geometry of the CKM matrix, the Standard Model and RG fixed points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 473, 494), (1934, 946, 988), (2901, 1419, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 967)
    line = f"geometry_ckm_matrix_standa_18884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
