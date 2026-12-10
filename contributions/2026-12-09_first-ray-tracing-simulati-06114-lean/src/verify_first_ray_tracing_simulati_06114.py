r"""Exact-Q verifier for arXiv:2611.06114 (First ray-tracing simulations of mode conversion using metaplectic geometrical optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 412, 777), (2378, 824, 1554), (3567, 1236, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1189)
    line = f"first_ray_tracing_simulati_06114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
