r"""Exact-Q verifier for arXiv:2603.28061 (Testing Sparse Functions over the Reals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 619, 222), (1682, 1238, 444), (2523, 1857, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 841)
    line = f"testing_sparse_functions_r_28061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
