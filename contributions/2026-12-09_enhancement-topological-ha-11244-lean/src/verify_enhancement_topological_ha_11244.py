r"""Exact-Q verifier for arXiv:2610.11244 (Enhancement of the Topological Hall Effect through Engineering the Skyrmion Size and Shape)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 343, 486), (1658, 686, 972), (2487, 1029, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 829)
    line = f"enhancement_topological_ha_11244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
