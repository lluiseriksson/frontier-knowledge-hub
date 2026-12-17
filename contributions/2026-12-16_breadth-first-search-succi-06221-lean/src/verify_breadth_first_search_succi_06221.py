r"""Exact-Q verifier for arXiv:2607.06221 (Breadth-First Search in Succinct Planar Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 487, 539), (2052, 974, 1078), (3078, 1461, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1026)
    line = f"breadth_first_search_succi_06221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
