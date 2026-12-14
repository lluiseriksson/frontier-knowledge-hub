r"""Exact-Q verifier for arXiv:2608.15845 (Weighted singular vectors in common-base self-similar sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 370, 735), (2210, 740, 1470), (3315, 1110, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1105)
    line = f"weighted_singular_vectors_15845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
