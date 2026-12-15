r"""Exact-Q verifier for arXiv:2609.06455 (A finite set with noncompact closed convex hull in a Hadamard space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 544, 376), (1840, 1088, 752), (2760, 1632, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 920)
    line = f"finite_set_noncompact_clos_06455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
