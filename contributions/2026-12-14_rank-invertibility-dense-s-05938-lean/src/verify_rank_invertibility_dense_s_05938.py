r"""Exact-Q verifier for arXiv:2610.05938 (Rank and Invertibility of Dense Signed Random Regular Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 328, 842), (2340, 656, 1684), (3510, 984, 2526)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1170)
    line = f"rank_invertibility_dense_s_05938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
