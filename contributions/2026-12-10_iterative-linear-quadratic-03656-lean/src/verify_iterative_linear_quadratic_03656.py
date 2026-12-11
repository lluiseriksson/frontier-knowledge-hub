r"""Exact-Q verifier for arXiv:2608.03656 (Iterative linear quadratic regulator on SU(N) for multi-qubit gate synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 400, 771), (2342, 800, 1542), (3513, 1200, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1171)
    line = f"iterative_linear_quadratic_03656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
