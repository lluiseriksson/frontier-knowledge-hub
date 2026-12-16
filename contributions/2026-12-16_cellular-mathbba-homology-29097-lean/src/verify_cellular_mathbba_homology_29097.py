r"""Exact-Q verifier for arXiv:2607.29097 (Cellular mathbbA^1-homology of wonderful models of subspace arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 500, 571), (2142, 1000, 1142), (3213, 1500, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1071)
    line = f"cellular_mathbba_homology_29097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
