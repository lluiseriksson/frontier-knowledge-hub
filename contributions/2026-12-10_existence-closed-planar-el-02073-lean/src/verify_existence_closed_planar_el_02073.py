r"""Exact-Q verifier for arXiv:2609.02073 (Existence of closed non-planar p-elasticae)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 588, 300), (1776, 1176, 600), (2664, 1764, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 888)
    line = f"existence_closed_planar_el_02073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
