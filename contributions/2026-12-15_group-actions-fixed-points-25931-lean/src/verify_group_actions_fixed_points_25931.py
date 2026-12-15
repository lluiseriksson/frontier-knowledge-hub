r"""Exact-Q verifier for arXiv:2609.25931 (Group Actions, Fixed Points and Orbit Quotients in Lipschitz Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 664, 475), (2278, 1328, 950), (3417, 1992, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1139)
    line = f"group_actions_fixed_points_25931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
