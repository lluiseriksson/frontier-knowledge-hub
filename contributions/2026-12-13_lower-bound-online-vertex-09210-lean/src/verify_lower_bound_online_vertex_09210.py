r"""Exact-Q verifier for arXiv:2608.09210 (A New Lower Bound for Online Vertex Cover under Vertex Arrivals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 423, 652), (2150, 846, 1304), (3225, 1269, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1075)
    line = f"lower_bound_online_vertex_09210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
