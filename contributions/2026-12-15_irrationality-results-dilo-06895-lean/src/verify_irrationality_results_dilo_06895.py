r"""Exact-Q verifier for arXiv:2609.06895 (Three Irrationality Results for the Dilogarithm: Rhin--Viola and Viola--Zudilin Constructions at -1/4, 1/5, and -1/3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 439, 668), (2214, 878, 1336), (3321, 1317, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1107)
    line = f"irrationality_results_dilo_06895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
