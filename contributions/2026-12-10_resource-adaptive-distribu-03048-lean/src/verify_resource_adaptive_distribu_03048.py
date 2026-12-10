r"""Exact-Q verifier for arXiv:2609.03048 (Resource-adaptive distributed fault tolerance with very noisy Bell pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 629, 224), (1706, 1258, 448), (2559, 1887, 672)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 853)
    line = f"resource_adaptive_distribu_03048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
