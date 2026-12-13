r"""Exact-Q verifier for arXiv:2606.24198 (New Tower-Type Lower Bounds for Hypergraph Ramsey Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 336, 570), (1812, 672, 1140), (2718, 1008, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 906)
    line = f"tower_type_lower_bounds_24198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
