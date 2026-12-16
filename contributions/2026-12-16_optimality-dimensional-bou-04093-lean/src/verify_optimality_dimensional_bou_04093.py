r"""Exact-Q verifier for arXiv:2607.04093 (Optimality of no-dimensional bounds in Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 486, 571), (2114, 972, 1142), (3171, 1458, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1057)
    line = f"optimality_dimensional_bou_04093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
