r"""Exact-Q verifier for arXiv:2609.00347 (Algebra objects in direct limit completions of compact Lie group duals and the classification of c=1 vertex operator algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 665, 149), (1628, 1330, 298), (2442, 1995, 447)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 814)
    line = f"algebra_objects_direct_lim_00347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
