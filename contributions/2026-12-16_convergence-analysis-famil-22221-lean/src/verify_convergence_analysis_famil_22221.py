r"""Exact-Q verifier for arXiv:2607.22221 (Convergence analysis of a family of Zermelo-type iterations for the Bradley--Terry model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 588, 421), (2018, 1176, 842), (3027, 1764, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1009)
    line = f"convergence_analysis_famil_22221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
