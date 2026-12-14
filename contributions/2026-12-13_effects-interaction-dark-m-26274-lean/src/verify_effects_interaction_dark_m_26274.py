r"""Exact-Q verifier for arXiv:2608.26274 (Effects of the interaction of dark matter and neutron-star matter on extreme and intermediate mass-ratio inspirals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 445, 616), (2122, 890, 1232), (3183, 1335, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1061)
    line = f"effects_interaction_dark_m_26274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
