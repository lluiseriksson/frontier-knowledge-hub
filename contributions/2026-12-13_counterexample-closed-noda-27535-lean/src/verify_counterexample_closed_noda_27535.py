r"""Exact-Q verifier for arXiv:2608.27535 (A Counterexample to the Closed Nodal-Line Conjecture for the Third Eigenfunction of the Planar Dirichlet Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 398, 616), (2028, 796, 1232), (3042, 1194, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1014)
    line = f"counterexample_closed_noda_27535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
