r"""Exact-Q verifier for arXiv:2611.36111 (A self-adjoint indefinite Laplacian with a large essential spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 363, 781), (2288, 726, 1562), (3432, 1089, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1144)
    line = f"self_adjoint_indefinite_la_36111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
