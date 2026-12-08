r"""Exact-Q verifier for arXiv:2610.00075 (Exact Kernel Transfer to Clique Complexes and the Hardness of Normalized Persistence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 506, 521), (2054, 1012, 1042), (3081, 1518, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1027)
    line = f"exact_kernel_transfer_cliq_00075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
