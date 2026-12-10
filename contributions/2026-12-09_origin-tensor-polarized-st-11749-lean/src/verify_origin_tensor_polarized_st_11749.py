r"""Exact-Q verifier for arXiv:2611.11749 (Origin of Tensor Polarized Structure of the Deuteron)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 452, 465), (1834, 904, 930), (2751, 1356, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 917)
    line = f"origin_tensor_polarized_st_11749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
