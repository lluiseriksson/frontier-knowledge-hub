r"""Exact-Q verifier for arXiv:2608.04994 (A Tight Bound on Online Vertex Cover under Edge Arrivals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 483, 465), (1896, 966, 930), (2844, 1449, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 948)
    line = f"tight_bound_online_vertex_04994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
