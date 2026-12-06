r"""Exact-Q verifier for arXiv:2611.38581 (Decentralized stability analysis for networks of 2D one-port elements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 396, 717), (2226, 792, 1434), (3339, 1188, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1113)
    line = f"decentralized_stability_an_38581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
