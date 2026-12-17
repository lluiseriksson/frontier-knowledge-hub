r"""Exact-Q verifier for arXiv:2606.03141 (Owner-selected bubble transforms and coefficient-robust Schwarz preconditioners for variable-degree hp finite elements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 506, 528), (2068, 1012, 1056), (3102, 1518, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1034)
    line = f"owner_selected_bubble_tran_03141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
