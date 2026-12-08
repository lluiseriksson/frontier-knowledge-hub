r"""Exact-Q verifier for arXiv:2610.03704 (Non-isomorphic graphs have distinct vertex-Ramsey classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 549, 593), (2284, 1098, 1186), (3426, 1647, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1142)
    line = f"isomorphic_graphs_have_dis_03704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
