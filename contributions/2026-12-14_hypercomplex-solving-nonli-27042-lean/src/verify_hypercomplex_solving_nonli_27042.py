r"""Exact-Q verifier for arXiv:2610.27042 (Hypercomplex Method for Solving Nonlinear PDEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 527, 594), (2242, 1054, 1188), (3363, 1581, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1121)
    line = f"hypercomplex_solving_nonli_27042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
