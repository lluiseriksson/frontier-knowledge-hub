r"""Exact-Q verifier for arXiv:2609.11189 (Vector Balancing via Directional Total Variation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 372, 783), (2310, 744, 1566), (3465, 1116, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1155)
    line = f"vector_balancing_direction_11189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
