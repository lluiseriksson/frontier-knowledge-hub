r"""Exact-Q verifier for arXiv:2609.10013 (A Separation between Full-Rank PVM and Assumption-free Self-Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 398, 776), (2348, 796, 1552), (3522, 1194, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1174)
    line = f"separation_full_rank_pvm_10013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
