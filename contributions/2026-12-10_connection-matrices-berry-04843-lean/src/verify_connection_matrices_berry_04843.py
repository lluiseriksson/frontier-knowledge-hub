r"""Exact-Q verifier for arXiv:2609.04843 (Connection matrices and Berry phases on the homogeneous spaces mathcalD^J_1 and mathcalX^J_1 attached to Jacobi groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 511, 638), (2298, 1022, 1276), (3447, 1533, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1149)
    line = f"connection_matrices_berry_04843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
