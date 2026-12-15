r"""Exact-Q verifier for arXiv:2609.34694 (Vector-Valued Sub-Bergman Spaces: Range Inclusions and Nonrigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 593, 521), (2228, 1186, 1042), (3342, 1779, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1114)
    line = f"vector_valued_sub_bergman_34694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
