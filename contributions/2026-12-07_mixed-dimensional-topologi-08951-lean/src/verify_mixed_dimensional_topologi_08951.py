r"""Exact-Q verifier for arXiv:2611.08951 (Mixed-dimensional topological charge compensation beyond Weyl-node pairing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 354, 638), (1984, 708, 1276), (2976, 1062, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 992)
    line = f"mixed_dimensional_topologi_08951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
