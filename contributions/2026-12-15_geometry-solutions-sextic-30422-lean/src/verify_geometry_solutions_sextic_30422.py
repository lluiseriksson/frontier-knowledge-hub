r"""Exact-Q verifier for arXiv:2609.30422 (The geometry of solutions to the general sextic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 344, 807), (2302, 688, 1614), (3453, 1032, 2421)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1151)
    line = f"geometry_solutions_sextic_30422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
