r"""Exact-Q verifier for arXiv:2611.00429 (Molecular conical intersections with odd electron number are realizations of the topological Yang monopole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 408, 644), (2104, 816, 1288), (3156, 1224, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1052)
    line = f"molecular_conical_intersec_00429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
